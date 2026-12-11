// The SDK uses these saxes 6 events. The upstream declaration uses optional
// properties that are incompatible with exactOptionalPropertyTypes.
export class SaxesParser {
  constructor(options: { xmlns: true });
  on(event: "error", handler: (error: Error) => void): void;
  on(event: "opentag", handler: (tag: {
    uri: string;
    local: string;
    attributes: Record<string, { uri: string; local: string; value: string }>;
  }) => void): void;
  on(event: "closetag", handler: () => void): void;
  on(event: "text" | "cdata", handler: (text: string) => void): void;
  write(text: string): this;
  close(): this;
}
