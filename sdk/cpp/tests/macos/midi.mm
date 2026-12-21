// SPDX-License-Identifier: MIT
#include "ostf/tools_vst3_draft.hpp"
#import <Foundation/Foundation.h>

using namespace Steinberg;
namespace {
bool tick(id value) {
    return [value isKindOfClass:[NSNumber class]] &&
           CFGetTypeID((CFTypeRef)value) != CFBooleanGetTypeID() &&
           [value doubleValue] >= 0 && [value doubleValue] <= 9007199254740991.0 &&
           [value doubleValue] == [value longLongValue];
}
}

// Control thread only. The host retains the score, instrument route and Undo history.
tresult midiProposal(std::string_view body, char* buffer, uint32 capacity, uint32* size) {
    @autoreleasepool {
        NSData* data = [NSData dataWithBytes:body.data() length:body.size()];
        NSDictionary* request = [NSJSONSerialization JSONObjectWithData:data options:0 error:nullptr];
        if (![request isKindOfClass:[NSDictionary class]] || request.count != 4 ||
            !tick(request[@"revision"]) || ![request[@"revision"] isEqual:@1] ||
            ![request[@"target"] isEqual:@"track-tick-range"]) return kResultFalse;
        NSString* op = request[@"operation"];
        const bool edit = [op isEqual:@"example.org/add-adopt-midi-take-v1"];
        if (!edit && ![op isEqual:@"example.org/audition-midi-v1"]) return kResultFalse;
        NSDictionary* ctx = request[@"input"];
        if (![ctx isKindOfClass:[NSDictionary class]] || !tick(ctx[@"startTick"]) ||
            !tick(ctx[@"endTick"]) || !tick(ctx[@"revision"]) ||
            ![ctx[@"trackId"] isKindOfClass:[NSString class]] ||
            (edit && (![ctx[@"groupId"] isKindOfClass:[NSString class]] || !ctx[@"activeCompId"])))
            return kResultFalse;
        const auto length = [ctx[@"endTick"] longLongValue] - [ctx[@"startTick"] longLongValue];
        if (length < 2) return kResultFalse;
        const auto half = length / 2;
        NSArray* notes = @[@{@"start":@0, @"duration":@(half), @"pitch":@64, @"velocity":@90},
                           @{@"start":@(half), @"duration":@(length-half), @"pitch":@71, @"velocity":@84}];
        NSMutableDictionary* result = [NSMutableDictionary dictionaryWithDictionary:
            @{@"operation":op, @"context":ctx, @"notes":notes}];
        if (edit) result[@"id"] = [NSString stringWithFormat:@"idea-%lld", [ctx[@"revision"] longLongValue]];
        NSData* reply = [NSJSONSerialization dataWithJSONObject:result options:NSJSONWritingSortedKeys error:nullptr];
        if (!reply) return kResultFalse;
        return ostf::tools::vst3_draft::writeToolDescription(
            std::string_view(static_cast<const char*>(reply.bytes), reply.length), buffer, capacity, size);
    }
}
