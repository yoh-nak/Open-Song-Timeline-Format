// Standalone stored playback, with no embedded interpreter or engine.
#include "stored_duet.hpp"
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
static void run(const std::vector<fs::path>& args) {
    if (args.size()!=5) throw std::runtime_error("PROJECT RECEIPT TRUSTED_RECEIPT_SHA256 NEW_DIR");
    const auto duet=openStoredDuet(read(args[1],2000000),read(args[2],1024),args[3].u8string());
    const auto& mix=duet.audio.mix;
    const auto& dest=args[4];
    if (!fs::create_directory(dest)) throw std::runtime_error("new directory required");
    std::cout << mix.start << " " << mix.frames() << " " << duet.policy << '\n';
    for (const auto& voice : duet.audio.stems) {
        save(dest/(voice.first+".s16le"),voice.second.s16le);
        std::cout << voice.first << " " << duet.cast.at(voice.first) << " "
                  << duet.approximations.at(voice.first) << '\n';
    }
    save(dest/"mix.s16le",mix.s16le);
    // Read non-aligned blocks from before the pickup through the last tail.
    std::string blocks;
    const auto end=mix.start+std::int64_t(mix.frames());
    std::size_t total=0;
    for (auto at=mix.start-37;at<end+257;at+=257) {
        float block[257];
        total+=mix.read(at,block,257);
        blocks.append(reinterpret_cast<const char*>(block),sizeof block);
    }
    if (total!=mix.frames()) throw std::runtime_error("incomplete placement");
    save(dest/"blocks.f32",blocks);
}

#ifdef _WIN32
int wmain(int argc,wchar_t** argv) {
#else
int main(int argc,char** argv) {
#endif
    try { run(std::vector<fs::path>(argv,argv+argc)); return 0; }
    catch (const std::exception& e) { std::cerr << e.what() << '\n'; return 1; }
}
