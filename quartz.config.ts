import { QuartzConfig } from "./quartz/cfg"
import * as Plugin from "./quartz/plugins"

/**
 * Quartz 4 configuration for the Global Financial System Graph.
 * Analytics, Google Fonts and CDN-hosted assets are disabled: the site makes no third-party requests.
 */
const config: QuartzConfig = {
  configuration: {
    pageTitle: "Global Financial System Graph",
    pageTitleSuffix: "",
    enableSPA: true,
    enablePopovers: true,
    analytics: null,
    locale: "en-GB",
    baseUrl: "nstefanwilhelm.github.io/financial-system-graph",
    ignorePatterns: ["private", "templates", ".obsidian"],
    defaultDateType: "modified",
    theme: {
      fontOrigin: "local",
      cdnCaching: false,
      typography: {
        header: "Helvetica Neue",
        body: "Helvetica Neue",
        code: "SF Mono",
      },
      colors: {
        lightMode: {
          light: "#f7f7f5",
          lightgray: "#e2e5e9",
          gray: "#a2a9b2",
          darkgray: "#3b4450",
          dark: "#1e2833",
          secondary: "#3e6a8a",
          tertiary: "#6b8ba4",
          highlight: "rgba(62, 106, 138, 0.10)",
          textHighlight: "#d6e2ec88",
        },
        darkMode: {
          light: "#1b1d21",
          lightgray: "#2d3138",
          gray: "#5f6670",
          darkgray: "#c8cdd5",
          dark: "#e7e9ec",
          secondary: "#8fb0c9",
          tertiary: "#6b8ba4",
          highlight: "rgba(143, 176, 201, 0.12)",
          textHighlight: "#3e6a8a88",
        },
      },
    },
  },
  plugins: {
    transformers: [
      Plugin.FrontMatter(),
      Plugin.CreatedModifiedDate({
        priority: ["frontmatter", "git", "filesystem"],
      }),
      Plugin.SyntaxHighlighting({
        theme: {
          light: "github-light",
          dark: "github-dark",
        },
        keepBackground: false,
      }),
      Plugin.ObsidianFlavoredMarkdown({ enableInHtmlEmbed: false }),
      Plugin.GitHubFlavoredMarkdown(),
      Plugin.TableOfContents(),
      Plugin.CrawlLinks({ markdownLinkResolution: "shortest" }),
      Plugin.Description(),
    ],
    filters: [Plugin.RemoveDrafts()],
    emitters: [
      Plugin.AliasRedirects(),
      Plugin.ComponentResources(),
      Plugin.ContentPage(),
      Plugin.FolderPage(),
      Plugin.TagPage(),
      Plugin.ContentIndex({
        enableSiteMap: true,
        enableRSS: true,
      }),
      Plugin.Assets(),
      Plugin.Static(),
      Plugin.Favicon(),
      Plugin.NotFoundPage(),
    ],
  },
}

export default config
