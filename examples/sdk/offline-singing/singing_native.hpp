#pragma once
// Example only. Calls require an initialized CPython runtime and the GIL.
// After render(), PCM owns its storage and read() needs no interpreter.
#include <Python.h>
#include <algorithm>
#include <cstdint>
#include <limits>
#include <map>
#include <memory>
#include <stdexcept>
#include <string>
#include <vector>

namespace singing_example {
struct PCM {
    std::int64_t start;
    std::string s16le;
    std::size_t frames() const noexcept { return s16le.size()/2; }

    // Absolute frame clock. Caller supplies count writable floats.
    std::size_t read(std::int64_t at, float* out, std::size_t count) const noexcept {
        std::size_t copied = 0;
        for (std::size_t i=0; i<count; ++i) {
            // Unsigned subtraction also handles negative pickup frames.
            const auto index = std::uint64_t(at) - std::uint64_t(start);
            if (at >= start && index < frames()) {
                const auto offset = std::size_t(index)*2;
                const int bits = static_cast<unsigned char>(s16le[offset]) +
                                 256*static_cast<unsigned char>(s16le[offset+1]);
                out[i] = float(bits >= 32768 ? bits-65536 : bits)/32768.f;
                ++copied;
            } else out[i] = 0;
            if (at == std::numeric_limits<std::int64_t>::max()) {
                std::fill(out+i+1,out+count,0.f);
                break;
            }
            ++at;
        }
        return copied;
    }
};
using Routes = std::map<std::string,std::vector<std::string>>;
struct Plan { std::string id; bool ready; std::string json; };
struct Audio { PCM mix; std::map<std::string,PCM> stems; };

namespace detail {
struct Release { void operator()(PyObject* p) const { Py_DECREF(p); } };
using Ref = std::unique_ptr<PyObject,Release>;
inline PyObject* checked(PyObject* p) {
    if (!p) {
        Ref value(PyErr_GetRaisedException());
        Ref text(value ? PyObject_Str(value.get()) : nullptr);
        const char* why = text ? PyUnicode_AsUTF8(text.get()) : nullptr;
        PyErr_Clear();
        throw std::runtime_error(why ? why : "Python adapter failure");
    }
    return p;
}
inline Ref string(const std::string& s) {
    return Ref(checked(PyUnicode_DecodeUTF8(s.data(),Py_ssize_t(s.size()),"strict")));
}
inline Ref call(const std::string& score, const Routes& routes, const std::string* id) {
    Ref module(checked(PyImport_ImportModule("native_singing")));
    Ref invoke(checked(PyObject_GetAttrString(module.get(),"invoke")));
    Ref source(checked(PyBytes_FromStringAndSize(score.data(),Py_ssize_t(score.size()))));
    Ref table(checked(PyDict_New()));
    for (const auto& route : routes) {
        auto key = string(route.first);
        Ref args(checked(PyList_New(0)));
        for (const auto& arg : route.second) {
            auto item = string(arg);
            if (PyList_Append(args.get(),item.get()) < 0) checked(nullptr);
        }
        if (PyDict_SetItem(table.get(),key.get(),args.get()) < 0) checked(nullptr);
    }
    auto token = id ? string(*id) : Ref(Py_NewRef(Py_None));
    return Ref(checked(PyObject_CallFunctionObjArgs(invoke.get(),source.get(),table.get(),token.get(),nullptr)));
}
inline PyObject* field(PyObject* tuple, int n) { return checked(PyTuple_GetItem(tuple,n)); }
inline std::string bytes(PyObject* obj) {
    char* p=nullptr;
    Py_ssize_t n=0;
    if (PyBytes_AsStringAndSize(obj,&p,&n)<0) checked(nullptr);
    return std::string(p,std::size_t(n));
}
inline std::string text(PyObject* obj) {
    Py_ssize_t n=0;
    const char* p=PyUnicode_AsUTF8AndSize(obj,&n);
    if (!p) checked(nullptr);
    return std::string(p,std::size_t(n));
}
inline PCM pcm(PyObject* obj) {
    const auto start=PyLong_AsLongLong(field(obj,0));
    if (PyErr_Occurred()) checked(nullptr);
    const auto count=PyLong_AsSize_t(field(obj,1));
    if (PyErr_Occurred()) checked(nullptr);
    PCM result{start,bytes(field(obj,2))};
    if (result.s16le.size()%2 || result.frames()!=count) throw std::runtime_error("PCM length");
    return result;
}
} // namespace detail

inline Plan inspect(const std::string& score, const Routes& routes) {
    auto reply=detail::call(score,routes,nullptr);
    return {detail::text(detail::field(reply.get(),0)),detail::field(reply.get(),1)==Py_True,
            detail::bytes(detail::field(reply.get(),2))};
}
inline Audio render(const std::string& score, const Routes& routes, const std::string& planId) {
    auto reply=detail::call(score,routes,&planId);
    Audio result{detail::pcm(detail::field(reply.get(),0)),{}};
    auto* stems=detail::field(reply.get(),1);
    const auto n=PyList_Size(stems);
    if (n<0) detail::checked(nullptr);
    for (Py_ssize_t i=0; i<n; ++i) {
        auto* row=detail::checked(PyList_GetItem(stems,i));
        if (!result.stems.emplace(detail::text(detail::field(row,0)),
                                  detail::pcm(detail::field(row,1))).second)
            throw std::runtime_error("duplicate stem");
    }
    return result;
}
} // namespace singing_example
