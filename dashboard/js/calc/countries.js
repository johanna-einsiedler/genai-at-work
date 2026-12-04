// countries.js — one reading of the arms' free-text `countries` column for every figure that needs a country (4 Dec 2026).
// Before, the world map kept its own table of the names in the 109-paper release and the occupations figure matched the exact
// string "United States": with release v7 thirteen names fell out of the map (Canada, Poland, "U.S.", ...) and their studies were
// counted as "online or not stated", and 13 US studies were missed. Here a name is tidied (case, dots, a leading "the"), looked
// up among the English names of every ISO code the World Bank classifies (the browser's own list, Intl.DisplayNames) and among
// the spellings below, and comes back as an ISO code, as a region, as "not said", or as unknown, so that a figure can say what
// it could not place instead of dropping it.
//
// Regions and income groups: the World Bank's country classification as its API gave it on 4 Dec 2026
// (api.worldbank.org/v2/country, 217 economies; fiscal year 2027). The Bank's group "Middle East, North Africa, Afghanistan &
// Pakistan" is labelled "Middle East & North Africa" here for the length of the row label. Taiwan is not in the Bank's list
// and is set by hand, as before.
const BY_REGION = {
  "East Asia & Pacific": {
    AS: "high", AU: "high", BN: "high", CN: "upper", FJ: "upper", FM: "upper", GU: "high", HK: "high", ID: "upper", JP: "high", KH: "lower", KI: "lower",
    KP: "low", KR: "high", LA: "lower", MH: "upper", MM: "lower", MN: "upper", MO: "high", MP: "high", MY: "upper", NC: "high", NR: "high", NZ: "high",
    PF: "high", PG: "lower", PH: "upper", PW: "high", SB: "lower", SG: "high", TH: "upper", TL: "lower", TO: "upper", TV: "upper", TW: "high", VN: "upper",
    VU: "lower", WS: "upper",
  },
  "Europe & Central Asia": {
    AD: "high", AL: "upper", AM: "upper", AT: "high", AZ: "upper", BA: "upper", BE: "high", BG: "high", BY: "upper", CH: "high", CY: "high", CZ: "high",
    DE: "high", DK: "high", EE: "high", ES: "high", FI: "high", FO: "high", FR: "high", GB: "high", GE: "upper", GI: "high", GL: "high", GR: "high",
    HR: "high", HU: "high", IE: "high", IM: "high", IS: "high", IT: "high", JG: "high", KG: "lower", KZ: "upper", LI: "high", LT: "high", LU: "high",
    LV: "high", MC: "high", MD: "upper", ME: "upper", MK: "upper", NL: "high", NO: "high", PL: "high", PT: "high", RO: "high", RS: "upper", RU: "high",
    SE: "high", SI: "high", SK: "high", SM: "high", TJ: "lower", TM: "upper", TR: "upper", UA: "upper", UZ: "lower", XK: "upper",
  },
  "Latin America & Caribbean": {
    AG: "high", AR: "upper", AW: "high", BB: "high", BO: "lower", BR: "upper", BS: "high", BZ: "upper", CL: "high", CO: "upper", CR: "high", CU: "upper",
    CW: "high", DM: "upper", DO: "upper", EC: "upper", GD: "upper", GT: "upper", GY: "high", HN: "lower", HT: "lower", JM: "upper", KN: "high", KY: "high",
    LC: "upper", MF: "high", MX: "upper", NI: "lower", PA: "high", PE: "upper", PR: "high", PY: "upper", SR: "upper", SV: "upper", SX: "high", TC: "high",
    TT: "high", UY: "high", VC: "upper", VE: "lower", VG: "high", VI: "high",
  },
  "Middle East & North Africa": {
    AE: "high", AF: "low", BH: "high", DJ: "lower", DZ: "upper", EG: "lower", IL: "high", IQ: "upper", IR: "upper", JO: "upper", KW: "high", LB: "lower",
    LY: "upper", MA: "lower", MT: "high", OM: "high", PK: "lower", PS: "lower", QA: "high", SA: "high", SY: "low", TN: "lower", YE: "low",
  },
  "North America": {
    BM: "high", CA: "high", US: "high",
  },
  "South Asia": {
    BD: "lower", BT: "lower", IN: "lower", LK: "upper", MV: "upper", NP: "lower",
  },
  "Sub-Saharan Africa": {
    AO: "lower", BF: "low", BI: "low", BJ: "lower", BW: "upper", CD: "low", CF: "low", CG: "lower", CI: "lower", CM: "lower", CV: "upper", ER: "low",
    ET: "low", GA: "upper", GH: "lower", GM: "low", GN: "lower", GQ: "upper", GW: "low", KE: "lower", KM: "lower", LR: "low", LS: "lower", MG: "low",
    ML: "low", MR: "lower", MU: "upper", MW: "low", MZ: "low", NA: "lower", NE: "low", NG: "lower", RW: "low", SC: "high", SD: "low", SL: "low",
    SN: "lower", SO: "low", SS: "low", ST: "lower", SZ: "lower", TD: "low", TG: "lower", TZ: "lower", UG: "low", ZA: "upper", ZM: "lower", ZW: "lower",
  },
};
export const WB = {};                                          // ISO code -> [region, income group: high | upper | lower | low]
for (const [region, cs] of Object.entries(BY_REGION)) for (const [iso, income] of Object.entries(cs)) WB[iso] = [region, income];

// spellings the browser's list does not carry: abbreviations, older or longer names, parts of a country
const ALIAS = {
  "us": "US", "usa": "US", "u s": "US", "u s a": "US", "united states of america": "US", "america": "US",
  "uk": "GB", "u k": "GB", "great britain": "GB", "britain": "GB", "england": "GB", "scotland": "GB", "wales": "GB", "northern ireland": "GB",
  "uae": "AE", "u a e": "AE", "korea": "KR", "republic of korea": "KR", "south korea": "KR", "russia": "RU", "russian federation": "RU",
  "czech republic": "CZ", "czechia": "CZ", "turkey": "TR", "turkiye": "TR", "türkiye": "TR", "vietnam": "VN", "viet nam": "VN",
  "hong kong": "HK", "macau": "MO", "macao": "MO", "taiwan": "TW", "mainland china": "CN", "peoples republic of china": "CN", "prc": "CN",
  "iran": "IR", "syria": "SY", "laos": "LA", "ivory coast": "CI", "cote divoire": "CI", "bosnia": "BA", "bosnia and herzegovina": "BA",
  "holland": "NL", "netherlands": "NL", "palestine": "PS", "myanmar": "MM", "burma": "MM", "north macedonia": "MK", "macedonia": "MK",
  "dr congo": "CD", "democratic republic of the congo": "CD", "drc": "CD", "congo": "CG", "tanzania": "TZ", "bolivia": "BO", "venezuela": "VE",
  "moldova": "MD", "brunei": "BN", "cape verde": "CV", "swaziland": "SZ", "eswatini": "SZ", "the gambia": "GM", "gambia": "GM", "kosovo": "XK",
};
// a region names no country; Europe's names also name a World Bank region
export const EUROPE_NAMES = new Set(["europe", "european union", "eu", "central europe", "western europe", "eastern europe", "northern europe", "southern europe", "nordic countries", "scandinavia"]);
const REGION_NAMES = new Set([...EUROPE_NAMES, "asia", "americas", "latin america", "africa", "middle east", "north america", "south america", "oceania",
  "global", "worldwide", "international", "multiple countries", "multi-country", "several countries", "various countries"]);
const UNSAID = new Set(["online, unspecified", "online unspecified", "online", "unspecified", "not stated", "not specified", "not reported", "unknown", "none", "n/a", "na", ""]);

const tidy = (s) => String(s ?? "").toLowerCase().normalize("NFKD").replace(/[\u0300-\u036f]/g, "").replace(/[’'`]/g, "").replace(/[.]/g, " ")
  .replace(/\s+/g, " ").trim().replace(/^the /, "");
let byName = null;
function table() {
  if (byName) return byName;
  byName = new Map();
  let names = null;
  try { names = new Intl.DisplayNames(["en"], { type: "region" }); } catch (e) { /* an old browser: the spellings above still work */ }
  if (names) for (const iso of Object.keys(WB)) { try { const n = names.of(iso); if (n && n !== iso) byName.set(tidy(n), iso); } catch (e) { /* a code the browser does not know */ } }
  for (const [k, v] of Object.entries(ALIAS)) byName.set(tidy(k), v);
  return byName;
}

// the names of one arm's `countries` value: a list or a text with ";" between the names
export const placeNames = (v) => (Array.isArray(v) ? v : [v]).flatMap((x) => String(x ?? "").split(";")).map((x) => x.trim()).filter((x, i, a) => x || a.length === 1);
// what a name is: { iso } a country, { region: true, europe } a region, { unsaid: true }, or { unknown: name }
export function place(name) {
  const t = tidy(name);
  const iso = table().get(t);
  if (iso) return { iso };
  if (UNSAID.has(t)) return { unsaid: true };
  if (REGION_NAMES.has(t)) return { region: true, europe: EUROPE_NAMES.has(t) };
  return { unknown: String(name).trim() };
}
export const countryIso = (name) => place(name).iso || null;
// the ISO codes an arm's `countries` value names
export const isoCodes = (v) => [...new Set(placeNames(v).map(countryIso).filter(Boolean))];
