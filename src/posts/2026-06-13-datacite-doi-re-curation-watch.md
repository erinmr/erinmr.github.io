---
title: "DataCite DOI Re-Curation Watch"
date: "2026-06-13"
permalink: "/2026/06/datacite-doi-re-curation-watch/"
categories: ["blog", "mgc"]
summary: "Need to keep track of improvements to your metadata? Try our new Re-Curation watch tool."
original_url: "https://metadatagamechangers.com/blog/2026/6/13/datacite-doi-re-curation-watch"
license: "CC BY 4.0"
changes: "Reformatted for this site."
---

*Cross-posted from the [Metadata Game Changers blog](https://metadatagamechangers.com/blog/2026/6/13/datacite-doi-re-curation-watch).*

## Ted Habermann and Erin Robinson, Metadata Game Changers

Cite this blog as: Habermann, T. and Robinson, E. (2026). DataCite DOI Re-Curation Watch. Front Matter. https://doi.org/10.59350/j4azv-4xa25

[Try our Re-Curation Watch Tool](https://metadata-game-changers.github.io/recuration-watch)

One of the most interesting developments in DOI land over the last several years is the increased understanding that DOI metadata must evolve over time to accommodate addition of new metadata, e.g. identifiers for people, organizations, publishers, or funders, or new related identifiers that emerge as the resource is referenced through time. In addition, DataCite metadata now supports several new resource types where updates could be critical. For example, instruments that are used multiple times and need to be tracked with relatedIdentifiers to document that usage or projects that might experience a variety of changes over time.

This topic emerged in a recent conversation about DataCite instrument metadata. When asked about metadata updates for instrument usage, the repository manager replied: “we need to build a versioning system before we can do that”. Developing, deploying, and maintaining new systems is always an expensive process. One of the reasons we use DataCite for DOIs is to take advantage of the amazing infrastructure they have developed and maintain for us. In fact, DataCite already provides the capability of tracking provenance ([DataCite, 2026](https://support.datacite.org/docs/tracking-provenance)). This capability was used by [Strecker 2025](https://arxiv.org/pdf/2412.05128v2) to explore changes in DataCite records as part of continuous maintenance and improvement efforts at repositories.

Metadata Game Changers maintains a small DataCite repository that contains mostly metadata records for internal and external projects we are involved with. Of course, these projects change over time as we share results with our partners or write papers and blogs about what we are doing and thinking about. Also, we use our [repository FAIRness tools](https://bit.ly/FAIRInsights) to help identify improvements we can make to our records, and we make those improvements as we try to provide good examples of complete project metadata, i.e. bright spots ([Habermann and Robinson, 2025](https://doi.org/10.59350/v2may-69s52)).

The DataCite activities API provides json output with PROV elements that are a bit cryptic, so we wanted an easier way to browse these data and progress that had been made in our re-curation efforts. Our first shot at this is now [available](https://bit.ly/recurationWatch) for testing. It retrieves and displays up to 2000 recently updated records from your repository and adds a “history” button that displays the history of updates for particular records. The history shows the number of changes that have been made to the record, the times that changes were made and what was changed in the record. We think it is a great tool for repositories that are updating their metadata through time and it is already available to DataCite repositories without the cost of developing and maintaining your own versioning system! Please let us know how it might be improved!

Many repositories are actively improving their DataCite metadata in many ways. This [gallery](https://bit.ly/RepositoryFAIRnessHistories) shows history grids for those improvement bright spots and this [notebook](https://bit.ly/DataCiteBecomingBright) shows the details.

Special thanks to DataCite for providing incredibly helpful support for improving our metadata!

Try or Re-Curation Watch Tool

## References

DataCite, 2026, Tracking Metadata Provenance, [https://support.datacite.org/docs/tracking-provenance](https://support.datacite.org/docs/tracking-provenance), accessed June 13, 2026.

Habermann, T. and Robinson E. (2025). DataCite Bright Spots – Repositories, Consortia, and Improvements. Front Matter. [https://doi.org/10.59350/v2may-69s52](https://doi.org/10.59350/v2may-69s52)

Strecker, D., 2025, How permanent are metadata for research data? Understanding changes in DataCite metadata, [https://arxiv.org/pdf/2412.05128v2](https://arxiv.org/pdf/2412.05128v2).
