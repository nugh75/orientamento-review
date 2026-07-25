import siteData from "./data/site-data.json";
import figuresData from "./data/figures.json";
import type { FiguresFile, SiteData } from "./types";

export const D = siteData as unknown as SiteData;
export const FIGURES = figuresData as FiguresFile;
