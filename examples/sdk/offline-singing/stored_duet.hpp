#pragma once
// Bounded control-thread reader for externally confirmed singing-transfer/2 stems.
#include "singing_pcm.hpp"
#include "ostf/ostfp_stored_zip.hpp"
#include <charconv>
#include <sstream>
#include <stdexcept>
#include <utility>

namespace singing_example {
struct StoredDuet {
    Audio audio;
    std::string policy;
    std::map<std::string,std::string> cast;
    std::map<std::string,std::uint64_t> approximations;
};

namespace playback_detail {
using Bytes = ostf::ByteSequence::Bytes;
inline void require(bool ok, const char* message) {
    if (!ok) throw std::runtime_error(message);
}
inline std::string line(std::istream& in) {
    std::string text;
    require(bool(std::getline(in,text)) && !in.eof() && !text.empty(),"invalid receipt");
    return text;
}
inline std::int64_t number(std::istream& in) {
    const auto s=line(in);
    std::int64_t n=0;
    const auto result=std::from_chars(s.data(),s.data()+s.size(),n);
    require(result.ec==std::errc{} && result.ptr==s.data()+s.size() &&
            std::to_string(n)==s,"invalid integer");
    return n;
}
inline std::uint32_t le32(const Bytes& b,std::size_t at) {
    return b[at] | (std::uint32_t(b[at+1])<<8) | (std::uint32_t(b[at+2])<<16) |
           (std::uint32_t(b[at+3])<<24);
}
inline PCM readWav(const ostf::OstfpStoredZipInspection& zip,const std::string& key,
                  const std::string& hash,std::int64_t start,std::uint64_t count) {
    const auto data=zip.readVerifiedMember("assets/"+key+".wav",{44+2*count,hash},2000000).copyBytes();
    const std::string header(reinterpret_cast<const char*>(data.data()),44);
    require(header.substr(0,4)=="RIFF" && le32(data,4)==data.size()-8 &&
            header.substr(8,8)=="WAVEfmt " && le32(data,16)==16 && le32(data,20)==65537 &&
            le32(data,24)==48000 && le32(data,28)==96000 && le32(data,32)==1048578 &&
            header.substr(36,4)=="data" && le32(data,40)==data.size()-44,"invalid mono WAV");
    return {start,std::string(reinterpret_cast<const char*>(data.data()+44),data.size()-44)};
}
inline int sample(const std::string& pcm,std::size_t offset) {
    const int bits=static_cast<unsigned char>(pcm[offset])+256*static_cast<unsigned char>(pcm[offset+1]);
    return bits>=32768 ? bits-65536 : bits;
}
} // namespace playback_detail

inline StoredDuet openStoredDuet(const ostf::ByteSequence::Bytes& archive,
                                  const ostf::ByteSequence::Bytes& receipt,
                                  const std::string& trustedReceiptSha256) {
    using namespace playback_detail;
    require(ostf::ByteSequence::capture(receipt,1024).identify().sha256==trustedReceiptSha256,
            "unconfirmed receipt");
    std::istringstream in(std::string(receipt.begin(),receipt.end()));
    require(line(in)=="singing-playback/1","receipt version");
    const auto packageHash=line(in), scoreHash=line(in);
    const auto zip=ostf::inspectOstfpStoredZip(archive,2000000,8,2000000);
    require(zip.original.identify().sha256==packageHash,"unconfirmed package");
    require(zip.readMember("score.ostf",2000000).identify().sha256==scoreHash,"score mismatch");
    const auto start=number(in), count=number(in);
    require(count>480 && count<=30*48000+480 && start>=-9007199254740991LL &&
            start<=9007199254740991LL-count,"invalid clock");
    StoredDuet result{};
    result.policy=line(in);
    require(result.policy=="exact" || result.policy=="allow-approximation","invalid IPA policy");
    for (const std::string voice : {"voice.lead","voice.lower"}) {
        require(line(in)==voice,"voice order");
        const auto singer=line(in);
        require(singer=="extended" || singer=="compact","invalid singer");
        const auto changes=number(in);
        require(changes>=0 && (!changes || result.policy=="allow-approximation"),"unapproved IPA");
        result.cast.emplace(voice,singer);
        result.approximations.emplace(voice,changes);
        result.audio.stems.emplace(voice,readWav(zip,voice+"."+singer,line(in),start,count));
    }
    require(in.peek()==std::char_traits<char>::eof(),"extra receipt fields");
    const auto& a=result.audio.stems.at("voice.lead").s16le;
    const auto& b=result.audio.stems.at("voice.lower").s16le;
    auto& mix=result.audio.mix;
    mix.start=start;
    mix.s16le.resize(a.size());
    for (std::size_t i=0;i<a.size();i+=2) {
        const int sum=sample(a,i)+sample(b,i);
        const auto value=std::uint16_t((sum-(sum<0 ? 1 : 0))/2);
        mix.s16le[i]=char(value&255);
        mix.s16le[i+1]=char(value>>8);
    }
    return result;
}
} // namespace singing_example
