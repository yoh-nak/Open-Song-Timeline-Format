// Standalone embedding example. This executable owns its interpreter.
#include "singing_native.hpp"
#include <filesystem>
#include <fstream>
#include <iostream>
#include <iterator>

namespace fs = std::filesystem;
using namespace singing_example;

static void save(const fs::path& path, const std::string& bytes) {
    std::ofstream out;
    out.exceptions(std::ios::badbit | std::ios::failbit);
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
    if (args.size()!=6 && args.size()!=7)
        throw std::runtime_error("expected ROOT PYTHON NODE SCORE NEW_DIR [PLAN_ID]");
    const auto root=fs::absolute(args[1]), dir=root/"examples/sdk/offline-singing";
    const auto python=fs::absolute(args[2]), node=fs::absolute(args[3]);
    std::ifstream file(args[4],std::ios::binary);
    if (!file) throw std::runtime_error("missing score");
    const std::string score{std::istreambuf_iterator<char>(file),{}};
    const Routes routes{
        {"voice.lead",{python.u8string(),"-B","-X","utf8",(dir/"continuous.py").u8string(),
                       "--singer","compact-unrounded"}},
        {"voice.lower",{node.u8string(),(dir/"harmonic.mjs").u8string()}}
    };
    init(python,root);
    const auto plan=inspect(score,routes);
    if (!plan.ready) { std::cerr << plan.json << '\n'; return 2; }
    const auto output=render(score,routes,args.size()==7 ? args[6].u8string() : plan.id);
    // No Python objects are retained by the application after this point.
    if (Py_FinalizeEx()<0) throw std::runtime_error("interpreter shutdown failed");
    if (!fs::create_directory(args[5])) throw std::runtime_error("new output directory required");
    const auto& dest=args[5];
    save(dest/"plan.json",plan.json);
    save(dest/"mix.s16le",output.mix.s16le);
    save(dest/"lead.s16le",output.stems.at("voice.lead").s16le);
    save(dest/"lower.s16le",output.stems.at("voice.lower").s16le);
    std::string blocks;
    for (auto at : {20888,23964,35999,60000,60900,60960}) {
        float block[257];
        auto overlap=output.mix.read(at,block,257);
        std::cout << at << " " << overlap << '\n';
        blocks.append(reinterpret_cast<const char*>(block),sizeof block);
    }
    save(dest/"blocks.f32",blocks);
    std::cout << plan.id << " " << output.mix.start << " " << output.mix.frames() << '\n';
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
