#pragma once
#include "shared_setup.hpp"

namespace instrument {
// Control-thread exchange of a prepared configuration, never live voice memory.
class StateTransfer {
public:
    struct Identity {
        std::string_view format, nameSpace, pluginId, version;
    };
    static constexpr Identity keys{"cpp17-source","org.open-song-timeline-format","instrument.keys","0.26.0-rc.1"};
    enum class Result { ok, unprepared, pluginMissing, identityMismatch, versionMismatch,
                        corruptState, invalidRate, invalidBlock, applyFailed, verificationFailed };
    static constexpr std::size_t maxBytes=SharedSetup::maxBytes+256;
    using Confirm=bool (*)(const SharedKeys&) noexcept;

    static Result save(const SharedKeys& source,std::string& out) {
        std::string setup;
        if (SharedSetup::encode(source,setup)!=SharedSetup::Status::ok) return Result::unprepared;
        std::string body="KeysState 1\n";
        for (auto field : {keys.format,keys.nameSpace,keys.pluginId,keys.version}) {
            body.append(field);
            body+='\n';
        }
        for (const auto& part : source.parts) body+=part.reuseReleased ? '1' : '0';
        body+='\n';
        body+=setup;
        std::string data=checksum(body)+body;
        out.swap(data);
        return Result::ok;
    }

    static Result restore(SharedKeys& live,double rate,std::string_view bytes,
                          const Identity* installed,Confirm confirm=nullptr) {
        if (bytes.size()>maxBytes || bytes.size()<10 || bytes.substr(0,9)!=checksum(bytes.substr(9)))
            return Result::corruptState;
        auto rest=bytes.substr(9);
        std::array<std::string_view,6> fields;
        for (auto& field : fields) {
            const auto end=rest.find('\n');
            if (!end || end==rest.npos) return Result::corruptState;
            field=rest.substr(0,end);
            if (field.find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._- ")!=field.npos)
                return Result::corruptState;
            rest.remove_prefix(end+1);
        }
        if (fields[0]!="KeysState 1")
            return fields[0].substr(0,10)=="KeysState " ? Result::versionMismatch : Result::corruptState;
        if (fields[5].size()!=2 || fields[5].find_first_not_of("01")!=rest.npos ||
            rest.empty() || rest.size()>SharedSetup::maxBytes) return Result::corruptState;
        if (!installed) return Result::pluginMissing;
        if (fields[1]!=keys.format || fields[2]!=keys.nameSpace || fields[3]!=keys.pluginId ||
            installed->format!=keys.format || installed->nameSpace!=keys.nameSpace ||
            installed->pluginId!=keys.pluginId) return Result::identityMismatch;
        if (fields[4]!=keys.version || installed->version!=keys.version) return Result::versionMismatch;
        if (!(rate>=32000 && rate<=192000)) return Result::invalidRate;

        SharedKeys staged;
        using Status=SharedSetup::Status;
        const auto status=SharedSetup::restore(staged,rate,rest);
        if (status==Status::unsupportedVersion) return Result::versionMismatch;
        if (status==Status::invalidFilter) {
            // Distinguish a valid cutoff above this host's limit from damaged settings.
            SharedKeys probe;
            if (SharedSetup::restore(probe,192000,rest)==Status::ok) return Result::applyFailed;
        }
        if (status!=Status::ok) return Result::corruptState;
        for (std::size_t i=0;i<2;++i)
            if (!staged.setReleaseReuse(i,fields[5][i]=='1')) return Result::applyFailed;
        std::string readback;
        if (save(staged,readback)!=Result::ok || readback!=bytes || (confirm && !confirm(staged)))
            return Result::verificationFailed;
        live=staged;
        return Result::ok;
    }
private:
    // CRC-32/ISO-HDLC detects accidental changes. It authenticates no sender.
    static std::string checksum(std::string_view body) {
        std::uint32_t crc=0xffffffffu;
        for (unsigned char byte : body) {
            crc^=byte;
            for (int bit=0;bit<8;++bit) crc=(crc>>1)^((crc&1) ? 0xedb88320u : 0u);
        }
        crc=~crc;
        std::string hex(8,'0');
        for (int i=7;i>=0;--i,crc>>=4) hex[i]="0123456789abcdef"[crc&15];
        return hex+'\n';
    }
};
} // namespace instrument
