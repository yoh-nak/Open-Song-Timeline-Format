#include "singing_native.hpp"
#include "hybrid_duet.hpp"
#include <filesystem>
#include <fstream>
#include <iostream>

namespace fs=std::filesystem;
using namespace singing_example;

static ostf::ByteSequence::Bytes read(const fs::path& path,std::uint64_t limit) {
    const auto size=fs::file_size(path);
    if (size>limit) throw std::runtime_error("input too large");
    ostf::ByteSequence::Bytes bytes(size);
    std::ifstream in(path,std::ios::binary);
    if (!in.read(reinterpret_cast<char*>(bytes.data()),std::streamsize(size)) ||
        in.peek()!=std::char_traits<char>::eof()) throw std::runtime_error("input changed");
    return bytes;
}
static void save(const fs::path& path,const std::string& bytes) {
    std::ofstream out;
    out.exceptions(std::ios::badbit|std::ios::failbit);
    out.open(path,std::ios::binary);
    out.write(bytes.data(),std::streamsize(bytes.size()));
    out.close();
}
static void init(const fs::path& python, const fs::path& root) {
    PyConfig config;
    PyConfig_InitIsolatedConfig(&config);
    config.write_bytecode=0;
    config.site_import=0;
    auto status=PyConfig_SetString(&config,&config.program_name,python.wstring().c_str());
    if (!PyStatus_Exception(status)) status=Py_InitializeFromConfig(&config);
    PyConfig_Clear(&config);
    if (PyStatus_Exception(status)) throw std::runtime_error("cannot initialize CPython");
    auto* paths=detail::checked(PySys_GetObject("path"));
    for (const auto& folder : {root/"sdk/python/src",root/"examples/sdk/offline-singing"}) {
        auto name=detail::string(folder.u8string());
        if (PyList_Insert(paths,0,name.get()) < 0) detail::checked(nullptr);
    }
}

static int run(const std::vector<fs::path>& args) {
    if (args.size()!=10 || (args[8]!="strict" && args[8]!="fallback"))
        throw std::runtime_error("ROOT PYTHON PROJECT RECEIPT PIN LEAD_ENGINE LOWER_ENGINE strict|fallback NEW_DIR");
    const auto archive=read(args[3],2000000);
    std::map<std::string,VoiceRenderer> engines;
    for (int i : {6,7}) {
        if (args[i]=="-") continue;
        engines.emplace(i==6 ? "voice.lead" : "voice.lower",
            [&,i](const std::string& voice,const std::string& singer) {
                if (!Py_IsInitialized()) init(fs::absolute(args[2]),fs::absolute(args[1]));
                using namespace singing_example::detail;
                Ref module(checked(PyImport_ImportModule("hybrid_voice")));
                Ref fn(checked(PyObject_GetAttrString(module.get(),"regenerate")));
                Ref data(checked(PyBytes_FromStringAndSize(reinterpret_cast<const char*>(archive.data()),
                                                           Py_ssize_t(archive.size()))));
                Ref reply(checked(PyObject_CallFunctionObjArgs(fn.get(),data.get(),string(voice).get(),
                    string(singer).get(),string(fs::absolute(args[2]).u8string()).get(),
                    string(fs::absolute(args[i]).u8string()).get(),nullptr)));
                return Rendition{text(field(reply.get(),0)),text(field(reply.get(),1)),pcm(field(reply.get(),2))};
            });
    }
    const auto result=renderDuet(archive,read(args[4],1024),args[5].u8string(),engines,args[8]=="strict");
    const auto& audio=result.duet.audio;
    if (!fs::create_directory(args[9])) throw std::runtime_error("new directory required");
    std::cout << audio.mix.start << " " << audio.mix.frames() << '\n';
    for (const auto& stem : audio.stems) {
        save(args[9]/(stem.first+".s16le"),stem.second.s16le);
        std::cout << stem.first << " " << result.duet.cast.at(stem.first) << " "
                  << result.decisions.at(stem.first) << '\n';
    }
    save(args[9]/"mix.s16le",audio.mix.s16le);
    return 0;
}

#ifdef _WIN32
int wmain(int argc,wchar_t** argv) {
#else
int main(int argc,char** argv) {
#endif
    int code=1;
    try { code=run(std::vector<fs::path>(argv,argv+argc)); }
    catch (const std::exception& e) { std::cerr << e.what() << '\n'; }
    if (Py_IsInitialized()) Py_FinalizeEx();
    return code;
}
