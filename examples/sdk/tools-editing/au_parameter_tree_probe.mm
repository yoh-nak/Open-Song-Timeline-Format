// Register and host a parameter-only AUv3 fixture inside one macOS process.
#import <AudioToolbox/AudioToolbox.h>
#import <Foundation/Foundation.h>

#include <cmath>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>

namespace {
constexpr AUParameterAddress lead_address = 0x0020000000000001ULL;
constexpr AUParameterAddress other_address = 1;
const AudioComponentDescription component{
    kAudioUnitType_Effect, 0x6f736770, 0x4f535446, 0, 0, // osgp, OSTF
};

AUParameter* gain_parameter(NSString* identifier, NSString* name, AUParameterAddress address) {
    return [AUParameterTree createParameterWithIdentifier:identifier name:name address:address min:0 max:100
        unit:kAudioUnitParameterUnit_Percent unitName:nil
        flags:(kAudioUnitParameterFlag_IsReadable | kAudioUnitParameterFlag_IsWritable)
        valueStrings:nil dependentParameters:nil];
}
}

@interface OSTFParameterFixture : AUAudioUnit
@end

@implementation OSTFParameterFixture {
    AUParameterTree* _fixtureTree;
}

- (instancetype)initWithComponentDescription:(AudioComponentDescription)description
                                      options:(AudioComponentInstantiationOptions)options
                                        error:(NSError**)error {
    self = [super initWithComponentDescription:description options:options error:error];
    if (self) {
        AUParameter* lead = gain_parameter(@"lead", @"Lead gain", lead_address);
        AUParameter* other = gain_parameter(@"other", @"Other gain", other_address);
        AUParameterGroup* group = [AUParameterTree createGroupWithIdentifier:@"mix" name:@"Mix"
            children:@[lead, other]];
        _fixtureTree = [AUParameterTree createTreeWithChildren:@[group]];
        lead.value = 75;
        other.value = 50;
    }
    return self;
}

- (AUParameterTree*)parameterTree {
    return _fixtureTree;
}
@end

namespace {
void publish(NSDictionary* result) {
    NSError* error = nil;
    NSData* data = [NSJSONSerialization dataWithJSONObject:result options:0 error:&error];
    if (!data) throw std::runtime_error(error.localizedDescription.UTF8String);
    std::cout.write(static_cast<const char*>(data.bytes), static_cast<std::streamsize>(data.length));
    std::cout << std::endl;
}

void list(AUParameterTree* tree) {
    NSMutableArray* parameters = [NSMutableArray array];
    for (AUParameter* parameter in tree.allParameters) {
        if (parameter.unit != kAudioUnitParameterUnit_Percent ||
            !(parameter.flags & kAudioUnitParameterFlag_IsReadable)) continue;
        [parameters addObject:@{
            @"id": [@(parameter.address) stringValue], @"name": parameter.displayName,
            @"type": @"number", @"unit": @"percent", @"minimum": @(parameter.minValue),
            @"maximum": @(parameter.maxValue), @"value": @(parameter.value),
            @"writable": @((parameter.flags & kAudioUnitParameterFlag_IsWritable) != 0),
        }];
    }
    publish(@{@"status": @"catalog", @"parameters": parameters});
}

void set(AUParameterTree* tree, std::istringstream& input) {
    AUParameterAddress address = 0;
    AUValue before = 0;
    AUValue after = 0;
    std::string trailing;
    if (!(input >> address >> before >> after) || input >> trailing ||
        !std::isfinite(before) || !std::isfinite(after)) {
        publish(@{@"status": @"invalid-value"});
        return;
    }
    AUParameter* parameter = [tree parameterWithAddress:address];
    if (!parameter || !(parameter.flags & kAudioUnitParameterFlag_IsWritable)) {
        publish(@{@"status": @"unsupported"});
    } else if (parameter.value != before) {
        publish(@{@"status": @"stale"});
    } else if (after < parameter.minValue || after > parameter.maxValue) {
        publish(@{@"status": @"invalid-value"});
    } else {
        parameter.value = after;
        publish(@{@"status": @"applied", @"value": @(parameter.value)});
    }
}
}

int main() {
    @autoreleasepool {
        try {
            [AUAudioUnit registerSubclass:[OSTFParameterFixture class] asComponentDescription:component
                name:@"OSTF: Parameter Tree Fixture" version:1];
            NSMutableDictionary<NSString*, AUAudioUnit*>* units = [NSMutableDictionary dictionary];
            for (NSString* key in @[@"mix", @"copy"]) {
                NSError* error = nil;
                AUAudioUnit* unit = [[AUAudioUnit alloc] initWithComponentDescription:component
                    options:kAudioComponentInstantiation_LoadInProcess error:&error];
                if (unit.parameterTree.allParameters.count != 2) {
                    const char* detail = error.localizedDescription.UTF8String;
                    throw std::runtime_error(detail ? detail : "fixture parameter tree is incomplete");
                }
                units[key] = unit;
            }
            if (units[@"mix"].parameterTree == units[@"copy"].parameterTree) {
                throw std::runtime_error("fixture instances share the same parameter tree");
            }
            publish(@{@"status": @"ready"});
            for (std::string line; std::getline(std::cin, line);) {
                @autoreleasepool {
                    std::istringstream input(line);
                    std::string operation;
                    input >> operation;
                    if (operation == "quit") break;
                    std::string key;
                    input >> key;
                    AUParameterTree* tree = units[[NSString stringWithUTF8String:key.c_str()]].parameterTree;
                    if (!tree) throw std::runtime_error("unknown AUv3 fixture instance");
                    if (operation == "list") list(tree);
                    else if (operation == "set") set(tree, input);
                    else throw std::runtime_error("unknown parameter tree probe operation");
                }
            }
        } catch (const std::exception& error) {
            std::cerr << error.what() << '\n';
            return 1;
        }
    }
}
