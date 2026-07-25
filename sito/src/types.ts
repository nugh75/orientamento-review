export type Cell = string | number | boolean | null | undefined;
export type Row = Record<string, Cell>;

export interface BibEntry {
  id: number;
  authors: string;
  year: string;
  title: string;
  citation: string;
  url: string;
  directUrl: string;
  linkType: string;
  group: string;
}

export interface TocItem {
  level: number;
  id: string;
  title: string;
}

export interface TimelinePoint {
  year: number;
  count: number;
  partial?: boolean;
}

export interface Meta {
  title: string;
  subtitle: string;
  edition: string;
  version: string;
  bibliographyCount: number;
  queryCount: number;
  studyCount: number;
  reportTableCount: number;
}

export interface SiteData {
  metrics: { label: string; value: number; note: string }[];
  toc: TocItem[];
  bibliography: BibEntry[];
  queries: Row[];
  volumes: Row[];
  scores: Row[];
  methods: Row[];
  themes: Row[];
  coverage: Row[];
  studies: Row[];
  keyStudies: Row[];
  evidenceAreas: Row[];
  italianPriority: Row[];
  journals: Row[];
  closeKey: Row[];
  italianClose: Row[];
  foreignClose: Row[];
  abbreviations: Row[];
  italianTimeline: TimelinePoint[];
  manualIntegrations: Row[];
  meta: Meta;
}

export interface Figure {
  src: string;
  title: string;
  caption: string;
  category: string;
  eyebrow: string;
}

export interface FiguresFile {
  categories: { id: string; label: string }[];
  figures: Figure[];
}

export type ViewName =
  | "home"
  | "report"
  | "dashboard"
  | "figures"
  | "tables"
  | "bibliography"
  | "downloads";
