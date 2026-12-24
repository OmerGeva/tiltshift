// Match the audit's BIN lists, including later numbers without a BIN label.
export function buildingNumbers(record){
  const cleaned=record.replace(/\b(?:doitt|object)\s*(?:id)?[\s:#-]*\d+\b/gi,' ');
  return cleaned.match(/(?<!\d)\d{7}(?!\d)/g)||[];
}
