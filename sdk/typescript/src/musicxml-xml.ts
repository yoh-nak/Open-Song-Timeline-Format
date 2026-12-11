import { SaxesParser } from "saxes";
import { inspectMusicXmlInitialTempo, MusicXmlTempoError, musicXmlSourceLimit } from "./musicxml-tempo.js";

interface ParsedElement {
  name: string;
  attributes: Record<string, string>;
  children: ParsedElement[];
  text: string;
}

function expandedName(uri: string, local: string): string {
  return uri ? `{${uri}}${local}` : local;
}

export function readMusicXml(source: Uint8Array): ParsedElement {
  if (source.byteLength > musicXmlSourceLimit) {
    throw new MusicXmlTempoError("input-limit", "The XML exceeds the 1 MiB input limit.");
  }
  let xml: string;
  try {
    xml = new TextDecoder("utf-8", { fatal: true }).decode(source);
  } catch {
    throw new MusicXmlTempoError("unsupported-document", "The input must be UTF-8 XML.");
  }
  const declaration = /^<\?xml\s[^?]*\bencoding\s*=\s*['"]([^'"]+)['"]/u.exec(xml);
  if ((declaration && declaration[1]?.toLowerCase() !== "utf-8") || /<!DOCTYPE|<!ENTITY/u.test(xml)) {
    throw new MusicXmlTempoError("unsupported-document", "Use UTF-8 XML without DTD or entity declarations.");
  }

  const parser = new SaxesParser({ xmlns: true });
  let root: ParsedElement | undefined;
  const stack: ParsedElement[] = [];
  parser.on("error", error => {
    throw new MusicXmlTempoError("invalid-xml", error.message);
  });
  parser.on("opentag", tag => {
    const attributes = Object.create(null) as Record<string, string>;
    for (const attribute of Object.values(tag.attributes)) {
      if (attribute.uri !== "http://www.w3.org/2000/xmlns/") {
        attributes[expandedName(attribute.uri, attribute.local)] = attribute.value;
      }
    }
    const element = { name: expandedName(tag.uri, tag.local), attributes, children: [], text: "" };
    const parent = stack.at(-1);
    if (parent) parent.children.push(element);
    else root = element;
    stack.push(element);
  });
  parser.on("closetag", () => { stack.pop(); });
  const addText = (text: string) => {
    const element = stack.at(-1);
    if (element && element.children.length === 0) element.text += text;
  };
  parser.on("text", addText);
  parser.on("cdata", addText);
  parser.write(xml).close();
  if (!root) throw new MusicXmlTempoError("invalid-xml", "Expected a document element.");
  return root;
}

/** Inspect a bounded MusicXML byte sequence without resolving external resources. */
export function inspectMusicXmlInitialTempoBytes(source: Uint8Array) {
  return inspectMusicXmlInitialTempo(readMusicXml(source));
}
