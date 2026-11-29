import { PageLayout, SharedLayout } from "./quartz/cfg"
import * as Component from "./quartz/components"

// Graph settings: tags are hidden so the view shows only institutional and mechanism nodes.
const indexGraph = Component.Graph({
  localGraph: {
    depth: -1,
    scale: 0.75,
    repelForce: 0.6,
    centerForce: 0.25,
    linkDistance: 28,
    fontSize: 0.55,
    showTags: false,
    focusOnHover: true,
  },
  globalGraph: {
    depth: -1,
    scale: 0.9,
    showTags: false,
    focusOnHover: true,
    enableRadial: true,
  },
})

const nodeGraph = Component.Graph({
  localGraph: {
    depth: 2,
    scale: 1.0,
    repelForce: 0.55,
    centerForce: 0.3,
    linkDistance: 30,
    fontSize: 0.6,
    showTags: false,
    focusOnHover: true,
  },
  globalGraph: {
    depth: -1,
    scale: 0.9,
    showTags: false,
    focusOnHover: true,
    enableRadial: true,
  },
})

// components shared across all pages
export const sharedPageComponents: SharedLayout = {
  head: Component.Head(),
  header: [],
  afterBody: [],
  footer: Component.Footer({
    links: {
      Methodology:
        "https://nstefanwilhelm.github.io/financial-system-graph/Methodology-and-Network-Metrics",
      Source: "https://github.com/nstefanwilhelm/financial-system-graph",
    },
  }),
}

// components for pages that display a single page (e.g. a single note)
export const defaultContentPageLayout: PageLayout = {
  beforeBody: [
    Component.ConditionalRender({
      component: Component.Breadcrumbs(),
      condition: (page) => page.fileData.slug !== "index",
    }),
    Component.ArticleTitle(),
    Component.ContentMeta(),
    Component.TagList(),
  ],
  left: [
    Component.PageTitle(),
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        {
          Component: Component.Search(),
          grow: true,
        },
        { Component: Component.Darkmode() },
        { Component: Component.ReaderMode() },
      ],
    }),
    Component.Explorer({ title: "Nodes" }),
  ],
  right: [
    Component.ConditionalRender({
      component: indexGraph,
      condition: (page) => page.fileData.slug === "index",
    }),
    Component.ConditionalRender({
      component: nodeGraph,
      condition: (page) => page.fileData.slug !== "index",
    }),
    Component.Backlinks(),
    Component.DesktopOnly(Component.TableOfContents()),
  ],
}

// components for pages that display lists of pages (e.g. tags or folders)
export const defaultListPageLayout: PageLayout = {
  beforeBody: [Component.Breadcrumbs(), Component.ArticleTitle(), Component.ContentMeta()],
  left: [
    Component.PageTitle(),
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        {
          Component: Component.Search(),
          grow: true,
        },
        { Component: Component.Darkmode() },
      ],
    }),
    Component.Explorer({ title: "Nodes" }),
  ],
  right: [nodeGraph],
}
