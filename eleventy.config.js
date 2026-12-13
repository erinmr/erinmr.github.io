import { feedPlugin } from "@11ty/eleventy-plugin-rss";

export default function (eleventyConfig) {
  eleventyConfig.addPassthroughCopy("src/assets");
  eleventyConfig.addPassthroughCopy("src/CNAME");
  eleventyConfig.addPassthroughCopy("src/favicon.ico");
  eleventyConfig.addPassthroughCopy({ "src/.nojekyll": ".nojekyll" });

  // Posts carried over from erinrobinson.info (WordPress)
  eleventyConfig.addCollection("posts", (api) =>
    api.getFilteredByGlob("src/posts/*.md").sort((a, b) => b.date - a.date)
  );
  // Posts carried over from openscienceleadershipcoaching.com (Squarespace)
  eleventyConfig.addCollection("coachingPosts", (api) =>
    api.getFilteredByGlob("src/coaching/posts/*.md").sort((a, b) => b.date - a.date)
  );
  eleventyConfig.addCollection("blog", (api) =>
    api
      .getFilteredByGlob(["src/posts/*.md", "src/coaching/posts/*.md"])
      .filter((p) => p.inputPath.includes("/coaching/posts/") || (p.data.categories || []).includes("blog"))
      .sort((a, b) => b.date - a.date)
  );
  eleventyConfig.addCollection("projectPosts", (api) =>
    api
      .getFilteredByGlob("src/posts/*.md")
      .filter((p) => (p.data.categories || []).some((c) => ["projects", "past", "talks", "coursework"].includes(c)))
      .sort((a, b) => b.date - a.date)
  );
  eleventyConfig.addCollection("everything", (api) =>
    api
      .getFilteredByGlob(["src/posts/*.md", "src/coaching/posts/*.md"])
      .sort((a, b) => b.date - a.date)
  );

  eleventyConfig.addFilter("inCategory", (posts, cat) =>
    (posts || []).filter((p) => (p.data.categories || []).includes(cat))
  );
  // Card image: the post's featured image, else the first image in its body
  eleventyConfig.addFilter("cardImage", (p) => {
    if (p.data.image) return p.data.image;
    const raw = p.rawInput || "";
    const m = /<img[^>]+src="([^"]+)"/.exec(raw) || /!\[[^\]]*\]\(([^)\s]+)/.exec(raw);
    return m ? m[1] : null;
  });
  // "2025-12" -> "Dec 2025", "2025" -> "2025", anything else as written
  eleventyConfig.addFilter("cvDate", (d) => {
    const m = /^(\d{4})-(\d{2})$/.exec(d || "");
    if (!m) return d;
    const months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
    return `${months[+m[2] - 1]} ${m[1]}`;
  });
  // Keep data order; group consecutive entries by year: [{year, items}]
  eleventyConfig.addFilter("byYear", (list) => {
    const out = [];
    for (const t of list || []) {
      const y = (/^\d{4}/.exec(t.date || "") || [t.date])[0];
      if (!out.length || out[out.length - 1].year !== y) out.push({ year: y, items: [] });
      out[out.length - 1].items.push(t);
    }
    return out;
  });
  eleventyConfig.addFilter("yearOf", (d) => (/^\d{4}/.exec(d || "") || [d])[0]);
  eleventyConfig.addFilter("limit", (arr, n) => (arr || []).slice(0, n));
  eleventyConfig.addFilter("readableDate", (d) =>
    new Date(d).toLocaleDateString("en-US", {
      year: "numeric",
      month: "long",
      day: "numeric",
      timeZone: "UTC",
    })
  );
  eleventyConfig.addFilter("isoDate", (d) => new Date(d).toISOString().slice(0, 10));
  eleventyConfig.addFilter("year", (d) => new Date(d).getUTCFullYear());

  eleventyConfig.addPlugin(feedPlugin, {
    type: "atom",
    outputPath: "/feed.xml",
    collection: { name: "everything", limit: 30 },
    metadata: {
      language: "en",
      title: "Erin Robinson",
      subtitle: "Posts from erinrobinson.info",
      base: "https://erinrobinson.info/",
      author: { name: "Erin Robinson" },
    },
  });

  return {
    dir: { input: "src", includes: "_includes", data: "_data", output: "_site" },
    markdownTemplateEngine: false,
    htmlTemplateEngine: "njk",
    templateFormats: ["md", "njk", "html"],
  };
}
