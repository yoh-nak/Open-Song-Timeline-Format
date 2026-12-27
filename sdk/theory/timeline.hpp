#pragma once
#include "functions.hpp"
#include <map>


namespace ostf::theory {
struct Event { Span span; std::string id; };
struct Harmony { Event event; Chord value; };
enum class Scope { track, clip, note, chord, section };
struct Target { Scope type; std::string id; };
struct Scale { Event event; Mask mask; std::vector<Target> targets; };
struct Gate { Span span; std::string id, clip; int pitch; };
// Display accumulators may combine several tracks beyond exact tick range.
struct WeightedFit {
    double inside = 0, total = 0;
    static WeightedFit note(Mask mask, int pitch, Tick duration) {
        if (!mask || duration <= 0) return {};
        return {(mask & bit(pitch)) ? double(duration) : 0.0,double(duration)};
    }
    int percent() const {
        if (!std::isfinite(inside) || !std::isfinite(total) || inside<0 || total<inside)
            throw std::invalid_argument("Invalid note weights");
        return total > 0 ? static_cast<int>(std::nearbyint(100.0*inside/total)) : -1;
    }
};
struct Fit {
    Tick inside = 0, total = 0;
    void add(Mask mask, int pitch, Tick duration) {
        if (!mask || duration <= 0) return;
        if (duration > max_tick-total) throw std::overflow_error("Unsafe fit weight");
        total += duration;
        if (bit(pitch) & mask) inside += duration;
    }
    int percent() const {
        return WeightedFit{double(inside),double(total)}.percent();
    }
};
struct Fits { Fit chord, scale; };
struct Cell {
    Span span{};
    std::string chord;
    Key key{-1,Mode::unknown,-1};
    std::vector<std::string> sections, scales;
    Fits local;
    Fit chord_fit;
};
struct Observation {
    std::size_t cell;
    std::string note, scale;
    bool ambiguous;
    Role role;
};
struct Analysis {
    std::vector<Cell> cells;
    std::vector<Observation> observations;
    std::map<std::string, Fit> chords, scales;
    std::map<std::pair<std::string,std::size_t>, Fits> clips;
    std::vector<Segment> segments;
    Functions functions;
};

struct Selection {
    std::string id;
    bool ambiguous = false;
    bool song = false;
};
struct Binding {
    std::size_t begin = 0, end = 0; // contiguous chord group, end exclusive
    Selection background;
    std::vector<std::string> individual;
};
struct TrackReport {
    Analysis analysis;
    std::vector<Binding> bindings;
    Fit song;
};
struct TrackOptions {
    std::string reference;
    bool song_only = false;
    bool observations = true;
    bool group_unclipped_by_chord = false;
    bool song_fit = true;
    // A projected note can occur several times with distinct gate IDs.
    std::map<std::string,std::string> source_notes;
    std::set<std::string> inactive_notes, inactive_clips;
};

class Timeline {
    std::map<std::string,Chord> chords;
    std::map<std::string,Scale> scales;
    std::vector<Cell> cells;
    std::vector<Segment> segments;
    Functions progression;
    Mask fallback;
    struct Edge { std::string id; int lane; bool on; };
public:
    Timeline(Tick end, const std::vector<Harmony>& chart, const std::vector<Scale>& modes,
             const std::vector<Event>& sections, const std::map<Tick,Key>& keys, Mask song = 0)
        : fallback(song) {
        validate({0,end});
        std::map<Tick,std::vector<Edge>> edges;
        edges[0]; edges[end];
        std::array<std::set<std::string>,3> seen, active;
        const auto place = [&](const Event& e, int lane) {
            validate(e.span);
            if (e.id.empty() || !seen[lane].insert(e.id).second || e.span.end > end)
                throw std::invalid_argument("Invalid event ID or range");
            edges[e.span.start].push_back({e.id,lane,true});
            edges[e.span.end].push_back({e.id,lane,false});
        };
        for (const auto& h : chart) { place(h.event,0); chords.emplace(h.event.id,h.value); }
        for (const auto& s : modes) { place(s.event,1); scales.emplace(s.event.id,s); }
        for (const auto& s : sections) place(s,2);
        for (const auto& item : keys) {
            if (item.first < 0 || item.first >= end) throw std::invalid_argument("Invalid key tick");
            edges[item.first];
        }
        Key key{-1,Mode::unknown,-1};
        for (auto it=edges.begin(); it->first < end; ++it) {
            const auto tick = it->first;
            for (const auto& edge : it->second) {
                if (edge.on) active[edge.lane].insert(edge.id);
                else active[edge.lane].erase(edge.id);
            }
            if (keys.count(tick)) key = keys.at(tick);
            Cell cell;
            cell.span = {tick,std::next(it)->first};
            cell.key = key;
            cell.scales.assign(active[1].begin(),active[1].end());
            cell.sections.assign(active[2].begin(),active[2].end());
            if (active[0].size() == 1) {
                cell.chord = *active[0].begin();
                if (!cells.empty() && cells.back().chord == cell.chord && !keys.count(tick))
                    segments.back().span.end = cell.span.end;
                else segments.push_back({cell.span,chords.at(cell.chord),key});
            }
            cells.push_back(std::move(cell));
        }
        progression = functions(segments);
    }

    const std::vector<Cell>& layout() const noexcept { return cells; }
    const Functions& labels() const noexcept { return progression; }
    const std::vector<Segment>& sequence() const noexcept { return segments; }

    Selection resolve(const Binding& binding, const std::string& note, const std::string& clip) const {
        auto selected = binding.background;
        for (const auto& id : binding.individual) {
            for (const auto& t : scales.at(id).targets) {
                if (!t.id.empty() && ((t.type == Scope::note && t.id == note) ||
                                      (t.type == Scope::clip && t.id == clip))) {
                    if (selected.ambiguous || !selected.id.empty()) return {"",true,false};
                    selected = {id,false,false};
                    break;
                }
            }
        }
        return selected;
    }

    TrackReport inspect(const std::string& track, const std::vector<Gate>& gates,
                        const TrackOptions& options = {}) const {
        const auto& reference = options.reference;
        if (track.empty() || (!reference.empty() && (!scales.count(reference) || options.song_only)))
            throw std::invalid_argument("Invalid scale reference or missing track ID");
        TrackReport report;
        auto& result = report.analysis;
        result.cells = cells;
        result.segments = segments;
        result.functions = progression;
        report.bindings.resize(cells.size());
        auto notes = options.inactive_notes, clips = options.inactive_clips;
        const auto source_id = [&](const Gate& n) -> const std::string& {
            auto it = options.source_notes.find(n.id);
            return it == options.source_notes.end() ? n.id : it->second;
        };
        for (const auto& gate : gates) {
            notes.insert(source_id(gate));
            clips.insert(gate.clip);
        }
        const auto covers = [&](const Cell& c,const Target& t) {
            if (t.id.empty()) return false;
            switch (t.type) {
                case Scope::track: return t.id == track;
                case Scope::chord: return t.id == c.chord;
                case Scope::section: return std::find(c.sections.begin(),c.sections.end(),t.id) != c.sections.end();
                default: return false;
            }
        };
        for (std::size_t i=0; i<cells.size(); ++i) {
            auto& b = report.bindings[i];
            const auto& c = cells[i];
            b.begin = i && c.chord == cells[i-1].chord ? report.bindings[i-1].begin : i;
            if (!options.song_only) for (const auto& id : c.scales) {
                if (!reference.empty() && id != reference) continue;
                const auto& targets = scales.at(id).targets;
                bool whole = targets.empty(), individual = false;
                for (const auto& t : targets) {
                    whole |= covers(c,t);
                    if (!t.id.empty()) individual |= (t.type == Scope::note && notes.count(t.id)) ||
                                                    (t.type == Scope::clip && clips.count(t.id));
                }
                if (whole) {
                    auto& bg = b.background;
                    bg = (bg.ambiguous || !bg.id.empty()) ? Selection{"",true,false} : Selection{id,false,false};
                } else if (individual) b.individual.push_back(id);
            }
            if (!b.background.ambiguous && b.background.id.empty() && reference.empty() && fallback)
                b.background.song = true;
        }
        std::set<std::string> ids;
        for (const auto& n : gates) {
            validate(n.span);
            if (n.pitch < 0 || n.pitch > 127 || n.id.empty() || !ids.insert(n.id).second)
                throw std::invalid_argument("Invalid gate or duplicate note ID");
            const auto& source = source_id(n);
            auto begin = std::lower_bound(cells.begin(),cells.end(),n.span.start,
                [](const Cell& c,Tick t) { return c.span.end <= t; });
            for (auto i=std::size_t(begin-cells.begin()); i<cells.size() && cells[i].span.start<n.span.end; ++i) {
                auto& c = result.cells[i];
                const auto length = std::min(c.span.end,n.span.end)-std::max(c.span.start,n.span.start);
                const auto& binding = report.bindings[i];
                const auto& owner = n.clip.empty() && options.group_unclipped_by_chord ? c.chord : n.clip;
                auto& clip = result.clips[{owner,binding.begin}];
                const auto h = c.chord.empty() ? Chord{} : chords.at(c.chord);
                if (!c.chord.empty()) result.chords[c.chord].add(h.mask(),n.pitch,length);
                c.local.chord.add(h.mask(),n.pitch,length);
                clip.chord.add(h.mask(),n.pitch,length);
                const auto applies = [&](const Target& t) {
                    return covers(c,t) || (!t.id.empty() && ((t.type == Scope::note && t.id == source)
                            || (t.type == Scope::clip && t.id == n.clip)));
                };
                // Region fits stay independent of the reference used for display.
                for (const auto& id : c.scales) {
                    const auto& s = scales.at(id);
                    if (s.targets.empty() || std::any_of(s.targets.begin(),s.targets.end(),applies))
                        result.scales[id].add(s.mask,n.pitch,length);
                }
                if (options.song_fit) report.song.add(fallback,n.pitch,length);
                const auto selected = resolve(binding,source,n.clip);
                const Mask mask = selected.song ? fallback :
                                  selected.id.empty() ? 0 : scales.at(selected.id).mask;
                c.local.scale.add(mask,n.pitch,length);
                clip.scale.add(mask,n.pitch,length);
                if (options.observations)
                    result.observations.push_back({i,n.id,selected.id,selected.ambiguous,role(n.pitch,h,mask)});
            }
        }
        for (std::size_t first=0; first<cells.size();) {
            std::size_t last = first;
            Fit sum;
            do {
                const auto f = result.cells[last++].local.chord;
                if (f.total > max_tick-sum.total) throw std::overflow_error("Unsafe chord weight");
                sum.total += f.total;
                sum.inside += f.inside;
            } while (last<cells.size() && report.bindings[last].begin == first);
            while (first<last) {
                report.bindings[first].end = last;
                result.cells[first++].chord_fit = sum;
            }
        }
        return report;
    }

    Analysis analyze(const std::string& track, const std::vector<Gate>& gates,
                     const std::string& reference = {}) const {
        TrackOptions options;
        options.reference = reference;
        options.song_fit = false;
        return inspect(track,gates,options).analysis;
    }
};
} // namespace ostf::theory
