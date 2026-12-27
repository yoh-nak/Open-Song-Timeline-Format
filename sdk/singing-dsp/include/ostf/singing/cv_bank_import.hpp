// SPDX-License-Identifier: MIT
#pragma once
#include "recorded_cv_bank.hpp"
#include <cstring>
#include <optional>
#include <limits>
#include <string_view>

namespace ostf::singing {

// Worker only. All filenames are opaque names in the supplied inventory.
// No filesystem lookup or callback into the host during playback.
class CVBankImport {
public:
    using Bank=RecordedCVBank;
    struct File {
        std::string name;
        const unsigned char* data=nullptr;
        std::size_t bytes=0;
    };
    enum class Encoding { utf8, kana932 };
    enum class Issue { ready, partial, rejected, empty, identity, limit, encoding,
                       name, duplicateFile, fields, number, missing, wave, recording };
    struct Row {
        Issue issue;
        unsigned line; // one-based physical line or inventory position
        std::string file{},alias{};
        Bank::Region region{};
        std::optional<Bank::Result> analysis{};
        bool extraFields=false;
    };
    struct Report {
        Issue issue;
        std::vector<Row> rows{};
        std::shared_ptr<const Bank> bank{};
    };
private:
    using View=std::string_view;
    static bool utf8(View s) noexcept {
        for (std::size_t i=0;i<s.size();) {
            const auto c=std::uint8_t(s[i++]);
            if (!c) return false;
            if (c<128) continue;
            if (c<0xc2 || c>0xf4) return false;
            unsigned n=c<0xe0?1:c<0xf0?2:3;
            if (n>s.size()-i) return false;
            const auto d=std::uint8_t(s[i]);
            if ((c==0xe0 && d<0xa0) || (c==0xed && d>=0xa0) ||
                (c==0xf0 && d<0x90) || (c==0xf4 && d>=0x90)) return false;
            while (n--) if ((std::uint8_t(s[i++])&0xc0)!=0x80) return false;
        }
        return true;
    }
    static bool kana932(View bytes,std::string& out) {
        for (std::size_t i=0;i<bytes.size();) {
            const auto c=std::uint8_t(bytes[i++]);
            if (c && c<128) { out+=char(c); continue; }
            if (i==bytes.size()) return false;
            const auto d=std::uint8_t(bytes[i++]);
            unsigned cp;
            if (c==0x82 && d>=0x9f && d<=0xf1) cp=0x3041+d-0x9f;
            else if (c==0x83 && d>=0x40 && d<=0x96 && d!=0x7f) cp=0x30a1+d-0x40-(d>0x7f);
            else if (c==0x81 && d==0x5b) cp=0x30fc;
            else return false; // host must transcode other characters to UTF-8
            out+=char(0xe0|(cp>>12));
            out+=char(0x80|((cp>>6)&63));
            out+=char(0x80|(cp&63));
        }
        return true;
    }
    static View trim(View s) noexcept {
        const auto a=s.find_first_not_of(" \t");
        return a==View::npos?View{}:s.substr(a,s.find_last_not_of(" \t")-a+1);
    }
    static bool waveName(View name) noexcept {
        if (name.size()<=4 || name.size()>1024 || name.find_first_of("/\\:\r\n")!=View::npos) return false;
        const auto ext=name.substr(name.size()-4);
        return ext[0]=='.' && (ext[1]=='W'||ext[1]=='w') &&
               (ext[2]=='A'||ext[2]=='a') && (ext[3]=='V'||ext[3]=='v');
    }
    static bool decimal(View s,double& value) noexcept {
        if (s.empty() || s.size()>32) return false;
        const bool negative=s.front()=='-';
        if (negative || s.front()=='+') s.remove_prefix(1);
        double n=0,scale=1;
        bool point=false,digit=false;
        for (char c:s) {
            if (!point && c=='.') { point=true; continue; }
            if (c<'0' || c>'9') return false;
            digit=true;
            n=n*10+(c-'0');
            if (point) scale*=10;
        }
        value=(negative?-n:n)/scale;
        return digit;
    }
    static unsigned u16(const unsigned char* p) noexcept { return p[0]+256u*p[1]; }
    static std::uint32_t u32(const unsigned char* p) noexcept {
        return u16(p)|(std::uint32_t(u16(p+2))<<16);
    }
    struct Wave {
        const unsigned char* data=nullptr;
        unsigned frames=0,hz=0,stride=0,width=0;
        bool floating=false;
        bool parse(const File& f) noexcept {
            const auto* p=f.data;
            if (!p || f.bytes<12 || std::memcmp(p,"RIFF",4) || std::memcmp(p+8,"WAVE",4) ||
                u32(p+4)!=f.bytes-8) return false;
            unsigned bytes=0;
            for (std::size_t i=12;i<f.bytes;) {
                if (f.bytes-i<8) return false;
                const auto* tag=p+i;
                const auto size=u32(tag+4);
                i+=8;
                const auto padded=std::uint64_t(size)+(size&1);
                if (padded>f.bytes-i) return false;
                if (!std::memcmp(tag,"fmt ",4)) {
                    if (hz || size<16) return false;
                    const auto format=u16(p+i),channels=u16(p+i+2),bits=u16(p+i+14);
                    hz=u32(p+i+4);
                    stride=u16(p+i+12);
                    floating=format==3;
                    if (!(format==1 || floating) || (floating && bits!=32) ||
                        (bits!=8 && bits!=16 && bits!=24 && bits!=32) ||
                        !channels || hz<8000 || hz>192000 || stride!=channels*(bits/8) ||
                        u32(p+i+8)!=std::uint64_t(hz)*stride) return false;
                    width=bits/8;
                } else if (!std::memcmp(tag,"data",4)) {
                    if (data || !size) return false;
                    data=p+i;
                    bytes=size;
                }
                i+=std::size_t(padded);
            }
            if (!data || !stride || bytes%stride) return false;
            frames=bytes/stride;
            return true;
        }
        float sample(unsigned index) const noexcept {
            const auto* p=data+std::size_t(index)*stride; // first channel
            if (floating) {
                const auto bits=u32(p);
                float x;
                static_assert(sizeof(x)==sizeof(bits) && std::numeric_limits<float>::is_iec559);
                std::memcpy(&x,&bits,sizeof(x));
                return x;
            }
            if (width==1) return (int(*p)-128)/128.f;
            std::int64_t word=u16(p);
            if (width>=3) word+=std::int64_t(p[2])<<16;
            if (width==4) word+=std::int64_t(p[3])<<24;
            const auto sign=std::int64_t(1)<<(width*8-1);
            if (word>=sign) word-=2*sign;
            return float(double(word)/double(sign));
        }
    };
public:
    static Report prepare(std::string id,std::string version,const std::vector<File>& files,
                          std::optional<View> table=std::nullopt,Encoding encoding=Encoding::utf8,
                          bool allowPartial=false) {
        if (id.empty() || version.empty() || !utf8(id) || !utf8(version)) return {Issue::identity};
        if (files.size()>65536 || (table && table->size()>2*1024*1024)) return {Issue::limit};
        std::map<View,const File*> names;
        for (const auto& f:files) {
            if (!waveName(f.name) || !utf8(f.name)) return {Issue::name};
            if (!names.emplace(f.name,&f).second) return {Issue::duplicateFile};
        }
        auto bank=std::make_shared<Bank>(std::move(id),std::move(version));
        Report out{Issue::empty};
        bool failed=false;
        auto add=[&](Row& row) {
            if (!waveName(row.file)) return Issue::name;
            if (row.alias.empty()) row.alias=row.file.substr(0,row.file.size()-4);
            auto match=names.find(row.file);
            if (match==names.end()) return Issue::missing;
            Wave wav;
            if (!wav.parse(*match->second)) return Issue::wave;
            std::vector<float> buffer;
            row.analysis=bank->addFrames({row.alias,{},"ja"},wav.frames,wav.hz,row.region,
                [&](unsigned start,unsigned count) {
                    buffer.resize(count);
                    for (unsigned j=0;j<count;++j) buffer[j]=wav.sample(start+j);
                    return buffer.data();
                });
            if (row.analysis->issue==Bank::Issue::limit) return Issue::limit;
            return row.analysis->issue==Bank::Issue::added?Issue::ready:Issue::recording;
        };
        auto parse=[&](Row& row,View line) {
            const auto eq=line.find('=');
            if (eq==View::npos) return Issue::fields;
            row.file=trim(line.substr(0,eq));
            line.remove_prefix(eq+1);
            double* values[]={&row.region.offsetMs,&row.region.consonantMs,&row.region.cutoffMs};
            for (unsigned field=0;field<4;++field) {
                const auto comma=line.find(',');
                if (field<3 && comma==View::npos) return Issue::fields;
                const auto token=trim(line.substr(0,comma));
                if (!field) row.alias=token;
                else if (!decimal(token,*values[field-1])) return Issue::number;
                if (comma!=View::npos) line.remove_prefix(comma+1);
                if (field==3) row.extraFields=comma!=View::npos;
            }
            return add(row);
        };
        if (!table) {
            for (const auto& f:files) {
                Row row{Issue::empty,unsigned(out.rows.size()+1),f.name};
                row.issue=add(row);
                failed|=row.issue!=Issue::ready;
                out.rows.push_back(std::move(row));
                if (out.rows.back().issue==Issue::limit) { out.issue=Issue::limit; return out; }
            }
        } else {
            View text=*table;
            std::string decoded;
            if (encoding==Encoding::kana932) {
                if (!kana932(text,decoded)) return {Issue::encoding};
                text=decoded;
            } else if (encoding!=Encoding::utf8 || !utf8(text)) return {Issue::encoding};
            if (text.substr(0,3)=="\xef\xbb\xbf") text.remove_prefix(3);
            unsigned number=0;
            while (!text.empty()) {
                const auto end=text.find_first_of("\r\n");
                const auto line=trim(text.substr(0,end));
                if (end==View::npos) text={};
                else text.remove_prefix(end+1+(text[end]=='\r' && end+1<text.size() && text[end+1]=='\n'));
                ++number;
                if (line.empty()) continue;
                if (out.rows.size()>=65536) { out.issue=Issue::limit; return out; }
                Row row{Issue::empty,number};
                row.issue=parse(row,line);
                failed|=row.issue!=Issue::ready;
                out.rows.push_back(std::move(row));
                if (out.rows.back().issue==Issue::limit) { out.issue=Issue::limit; return out; }
            }
        }
        if (!bank->size() || (failed && !allowPartial)) {
            if (failed) out.issue=Issue::rejected;
            return out;
        }
        out.issue=failed?Issue::partial:Issue::ready;
        out.bank=std::move(bank);
        return out;
    }
};
} // namespace ostf::singing
