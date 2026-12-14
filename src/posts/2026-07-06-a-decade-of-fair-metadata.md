---
title: "A Decade of FAIR Metadata"
date: "2026-07-06"
permalink: "/2026/07/a-decade-of-fair-metadata/"
categories: ["blog", "mgc"]
summary: "It has been a decade since the creation of the FAIR Principles and DataCite Metadata Schema Version 4. Which repositories have improved their metadata to address the FAIR Principles during this decade?"
original_url: "https://metadatagamechangers.com/blog/2026/7/6/a-decade-of-fair-metadata"
license: "CC BY 4.0"
changes: "Images copied to this site (large ones resized). Tables reformatted."
---

*Cross-posted from the [Metadata Game Changers blog](https://metadatagamechangers.com/blog/2026/7/6/a-decade-of-fair-metadata).*

## Ted Habermann and Erin Robinson, Metadata Game Changers

Cite this blog as: Habermann, T. and Robinson, E. (2026). A Decade of FAIR Metadata. Front Matter. https://doi.org/10.59350/dtj7x-jzt30

## Introduction

It has been a decade since the publication of the [FAIR Principles](https://doi.org/10.1038/sdata.2016.18) and [Version 4 of the DataCite Metadata Schema](https://doi.org/10.5438/0012). The schema has been [revised](https://doi.org/10.59350/wgret-2kd02) seven (almost eight) times since that release, adding many capabilities that are critical for implementing [all FAIR Principles](https://doi.org/10.5438/2chg-b074). Of course, capabilities in metadata schema do not translate to content in metadata without hard work across the entire research landscape, starting with researchers, and librarians, and extending to repositories, publishers and users. Doing this work depends on a core belief that complete metadata are a foundation for trustworthy data and actions that reflect that belief. Many times those actions are invisible. One of our goals is to analyze metadata to make that invisible work visible.

Many communities include individuals or groups whose behaviors and strategies enable them to find better solutions to problems than their peers while having access to the same resources and facing similar or worse challenges, termed bright spots ([Switch](https://heathbrothers.com/books/switch/), [Positive Deviance](https://positivedeviance.org/)). These bright spots contribute lessons learned while demonstrating that change can actually happen, even in the tightly constrained environments that characterize our communities.

We have identified several types of bright spots in the DataCite community: [repositories](https://doi.org/10.59350/v2may-69s52) or [universities](https://doi.org/10.59350/v6enq-99z90) with long-term histories of complete metadata and [consortia](https://metadatagamechangers.com/blog/2026/5/5/community-can-help-improve-metadata) with many member repositories with more complete metadata. Here, in celebration of the first FAIR decade, we look for repositories that have improved FAIR metadata completeness significantly during the last ten years. Some of these bright spots have been missed in previous work because their pre-improvement metadata are included in the long-term picture, dragging down their overall completeness. The approach used here, focused on improvements, finds those important targets.

## Methodology

DataCite includes nearly 1,800 members with over 4,000 repositories. For this work we are looking for repositories that 1) have been active for a decade and 2) have improved FAIR completeness of their metadata at some point during that time.

We addressed the first requirement by selecting 595 repositories that had registered DOIs since 2017. Most of these (540) had ten years of metadata to work with, others missed a few years in the decade. We selected yearly subsets from these repositories for each year with DataCite API queries like

[https://api.datacite.org/dois?registered=2026&client-id=dryad.dryad](https://api.datacite.org/dois?registered=2026&client-id=dryad.dryad), which yields metadata for records registered by the Dryad repository during 2026. This resulted in 5338 metadata years of data and 4.8 million metadata records. Random samples of 5000 records / year were selected in 51 cases when repositories had more than 5000 records in a year. The median number of records / year is 118. This is termed the “Overall Dataset” below.

We determined completeness, i.e. the percent of records that include each of the 61 metadata elements in each repository metadata year and [four FAIR use cases](https://doi.org/10.5438/2chg-b074) (Text, Identifiers, Connections, and Contacts) and we combined those numbers to determine “Total FAIRness”. The elements included in each use case are described in the [radar plot key](https://bit.ly/FAIRUseCasesForDataCite). We focused on total FAIR completeness to define bright spots in this dataset.

[Try our new tools for exploring FAIRness of your repository](https://bit.ly/RepositoryTools)

## Overall Dataset

The Overall Dataset defines the big picture and addresses changes in FAIRness across all of DataCite. The goal is to find repositories where completeness has changed, i.e. where the range between the maximum and minimum values is large. Table 1 shows minima, maxima, and median ranges for each use case and the total completeness. It shows, for example, that the maximum completeness range for the Text use case is 48.54% , i.e. a repository (Materials Physics and Mechanics (spbpu.mpm)) had a difference in maximum and minimum yearly completeness of 48.54% for the Text use case between 2017 and 2026. This, and the other maxima in Table 1 show that large changes have occurred in some repositories across the DataCite community during the last decade. The maximum ranges vary between 35% and 64% with the largest range being in the Identifiers use case. At the same time, the median ranges are below 10% except for the Identifiers use case at 11.7%, indicating that, overall, changes in completeness are rather small. In fact, all of the use cases include repositories that had no change in completeness between 2017 and 2026, so the minimum ranges in all cases are zero.

| | Text | Identifiers | Connections | Contacts | Total |
| --- | --- | --- | --- | --- | --- |
| maximum | 48.54% | 64.17% | 34.86% | 40.00% | 34.18% |
| median | 9.44% | 11.67% | 5.56% | 3.18% | 6.57% |
| minimum | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% |

Table 1. Minimum, average, maximum, and range of yearly average metadata completeness across 595 repositories and four FAIR use cases and Total between 2017 and 2026.

Figure 1. shows the distributions of ranges for the use cases and the total completeness. The diamonds and lines show the medians and the 25% and 75% quartiles. All of the use cases and the total show thin peaks of repositories with large changes and blobs of repositories with very little change, i.e. < 10%.

![](/assets/xposts/images.squarespace-cdn.com/content/v1/52ffa419e4b05b374032e6d9/7c57c116-6657-4e04-82ce-d6c8fe03f34b/rangeViolinPlotsAnnotated.png)

**Figure 1. Violin plot of the completeness ranges across 595 repositories and four FAIR use cases and total between 2017 and 2026. The diamonds and lines show the median values and 25% and 75% quartiles for each use case.**

## Bright Spots

Bright spots in this context are those repositories that show the largest changes in completeness over time. Figure 1 shows that bright spots exist for all use cases, and all of these certainly have lessons we all could learn, but we focused here on total completeness. The range distributions are shown above and the overall distribution of total completeness ranges is shown in Figure 2. The most common range is .04 to .05, and the median total range is 6.7%, confirming that changes in overall FAIRness of DataCite metadata are generally small over the first FAIR decade.

![](/assets/xposts/images.squarespace-cdn.com/content/v1/52ffa419e4b05b374032e6d9/11742648-7dd4-4cfa-a9e5-2921284b217c/totalCompletenessRange.png)

**Figure 2. Distribution of total completeness ranges across all repositories. Note from Table 1 that the overall median is 6.7%. Bright spots are selected as those with ranges >= 20%, shown in the green box.**

We defined bright spots as repositories with ranges of total completeness >= 20%, those in the green boxes in Figures 1 and 2. Table 2 shows these twenty-six repositories and their ranges for all use cases. The bright spots include universities, federal, generalist, and domain repositories from all over the world.

| Repository (id) | Text | Identifiers | Connections | Contacts | Total |
| --- | --- | --- | --- | --- | --- |
| University of Idaho / Research Computing and Data Services (nkn.nkn) | 41% | 64% | 16% | 10% | 34% |
| Purdue University Research Repository (purdue.purduelib) | 26% | 45% | 24% | 36% | 30% |
| Oregon State University (osu.osu) | 40% | 54% | 16% | 12% | 30% |
| DRYAD (dryad.dryad) | 30% | 59% | 18% | 1% | 30% |
| Centre for Cancer Registry Data (ZfKD) at the Robert Koch Institute (epua.zfkd) | 27% | 64% | 6% | 30% | 30% |
| ISRIC - World Soil Information (delft.isric) | 30% | 57% | 10% | 23% | 27% |
| Newcastle University (figshare.ncl) | 40% | 37% | 12% | 10% | 26% |
| Swiss Seismological Service, national earthquake monitoring and hazard center (ethz.sed) | 26% | 44% | 14% | 40% | 25% |
| Johns Hopkins Research Data Repository (gdcc.jhu) | 28% | 27% | 33% | 10% | 25% |
| University of Technology, Sydney (ardcx.uts) | 27% | 55% | 15% | 10% | 25% |
| Oxford Brookes University (bl.brookes) | 29% | 41% | 15% | 6% | 25% |
| Australian Data Archive (ada.repo) | 26% | 21% | 35% | 9% | 24% |
| e-cienciaDatos (gdcc.consorcio) | 25% | 36% | 29% | 8% | 23% |
| MAASTRO Clinic (delft.maastro) | 30% | 36% | 11% | 10% | 23% |
| Ag Data Commons (usda.usda) | 43% | 24% | 16% | 10% | 23% |
| GFZpublic (tib.gfzbib) | 24% | 51% | 7% | 8% | 22% |
| Flinders University Library Research Data (ardcx.flinders) | 19% | 46% | 12% | 4% | 22% |
| United States Antarctic Program Data Center (USAP-DC) (cul.grg) | 45% | 22% | 11% | 10% | 22% |
| Syracuse University Qualitative Data Repository (gdcc.syr-qdr) | 31% | 34% | 21% | 0% | 22% |
| King's College London (bl.kcl) | 30% | 36% | 13% | 9% | 21% |
| Summit, the SFU Research Repository (sfu.summit) | 33% | 33% | 11% | 10% | 21% |
| Curtin University Research Data Collection (ardcx.curtin) | 25% | 39% | 9% | 11% | 21% |
| Leibniz-Institut fuer Ostseeforschung Warnemuende (tib.iow) | 22% | 49% | 8% | 13% | 21% |
| DTIC Datacenter (dk.dtic) | 30% | 32% | 14% | 10% | 21% |
| World Glacier Monitoring Service (ethz.wgms) | 22% | 53% | 11% | 5% | 20% |
| Demographic Data Base (snd.ddb) | 17% | 28% | 11% | 30% | 20% |

Table 2. Ranges of use case completeness for 26 repositories between 2017 and 2026. These bright spots were selected because the range of total completeness was >= 20%.

The three repositories with the largest ranges are associated with universities. These top three repositories are generally small, i.e., several hundred or fewer records / year. and they generally show a pattern like that seen at the Purdue University Research Repository (PURR) in Figure 3. Sharp increases in completeness for all use cases occurred at PURR between 2017 and 2019 and completeness remained stable since that time, suggesting long-term stable processes. The exception to this is the big increase in identifiers during 2024. Short-term increases like this may reflect a special project focused on identifiers during 2024.

![](/assets/xposts/images.squarespace-cdn.com/content/v1/52ffa419e4b05b374032e6d9/514833b9-b0ec-4b09-bece-76137484e429/purdue.png)

**Figure 3. Yearly metadata completeness for four use cases and total for the Purdue University Research Repository. Note the increase in completeness that occurred between 2017 and 2019 and the stability since that increase.**

The next highest completeness range is observed in the Dryad repository, a generalist repository publishing well over 5000 records / year. The completeness data show two kinds of change at Dryad: 1) a [major refactoring](https://blog.datadryad.org/2019/09/24/new-dryad-is-here/) of the platform during 2020 which affected three of the four use cases and the total and 2) steady improvements for most use cases since that time.

![](/assets/xposts/images.squarespace-cdn.com/content/v1/52ffa419e4b05b374032e6d9/3e929c3e-8175-4a34-a506-f521b62034ae/dryad.png)

**Figure 4. Yearly metadata completeness for four use cases and total for the Dryad Repository. The data reflect a major change in the repository platform during 2020 that affected three use cases and continued gradual increases in completeness since that time.**

Understanding these changes in more detail requires simultaneous display of completeness for 61 metadata elements in four use cases over a decade for each repository. A grid of radar plots can accomplish this display changes in metadata completeness over time. Figure 5 shows such a plot for Dryad. Four use cases (rows) are shown for each year. As completeness increases, the radar plots fill up. [Keys](https://bit.ly/FAIRUseCasesForDataCite) for the plots give the documentation concepts included in each use case.

Figure 5 shows the history grid for Dryad. Total completeness for each year is shown in parentheses in the column titles. The increase in total completeness from 26% to 47+%, shown by the purple line in Figure 4, is clear in these numbers. The first row shows completeness for the text use case, shown below the plots, as 51% between 2017 and 2019, a jump to 64% during 2020, and a gradual increase to 81% after 2021. The [key](https://bit.ly/FAIRUseCasesForDataCite) for this use case indicates that the first jump is related to addition of author affiliations while the gradual increase after 2020 is spread across keywords, creation dates, and funders. The Identifiers use case in the second row of the Dryad grid clearly shows the results of a significant project that added identifiers for people and organizations to the data and addition of funder identifiers (at 4 o’clock) between 2020 and 2022. This increase in funder identifiers along with increases in technical information links at 11 o’clock in the third row contributed to the gradual increase in total completeness after 2020.

![](/assets/xposts/images.squarespace-cdn.com/content/v1/52ffa419e4b05b374032e6d9/4652e4b6-ca42-4c49-b723-d9c74a0373bb/Repository_dryad.dryad_Time_History_2026-06.png)

**Figure 5. A radar plot grid showing completeness details for four FAIR use cases (rows) that track completeness for sixty-one metadata elements across ten years (columns). The completeness increases shown in Figure 4 appear here as sharp increases in the filled parts of the radar plots between 2019 and 2020 and more subtle increases after that. The completeness for each use case is shown below the plots and the total completeness is shown in parentheses at the top of each column. Keys that list the elements in each use case and their positions in the plots are*[*available*](https://bit.ly/FAIRUseCasesForDataCite)*.**

These repository “history grids” pack decade long histories of 61 metadata elements into a single picture and take some getting used to. Similar plots are available for all repositories with total ranges >= 15% in this [gallery](https://bit.ly/RepositoryFAIRnessHistories). Together they clearly demonstrate that many paths are available to FAIR metadata and that improvements can occur quickly, perhaps in focused projects, or over years of gradual increases.

## Conclusion

The FAIR Principles, conceived a decade ago, are a very general set of guidelines for data and metadata management. They were conceived to be general enough to apply in many domains and settings. For example, the principles state that “Metadata are richly described with a plurality of accurate and relevant attributes”. To apply these principles to metadata, therefore, a set of documentation concepts that support Findability, Accessibility, Interoperability, and Reusability must be defined and mapped to the metadata dialect of interest. After the mapping is known, the metadata can be evaluated for FAIRness.

This process was applied to the DataCite metadata schema during [2019](https://doi.org/10.59350/kanrj-qt678) and has been used since that time to evaluate all DataCite repositories for FAIRness and to identify those repositories with outstanding metadata completeness, termed [bright spots](https://doi.org/10.59350/v2may-69s52).

In recognition of the tenth anniversary of the FAIR Principles, we used this approach to identify repositories that have improved the FAIRness of their DataCite metadata during the last ten years. We identified 26 repositories that have improved total completeness by more than 20% as bright spots (Table 2). These repositories have worked hard to take advantage of existing metadata schema capabilities to get beyond the traditional “citation and identification” use cases for DataCite. They realize that there is more to DataCite than “getting a DOI as quickly as possible” and act on that realization. It is worth noting that in most cases these improvements require sharing more existing metadata from internal repository systems rather than creating new metadata.

The bright spots reflect painstaking work by many people around the world. Hats off to them for providing great examples and lessons learned. Identification of bright spots and the amazing and outstanding work they do is important, but understanding the motivations and stories behind this work is even more important. These bright spots provide a foundation for finding and sharing those stories.

## Tools for Your Repository

Are you interested in exploring FAIRness of metadata in your repository using these use cases? We have been working on developing freely available tools for doing just that and, in addition, exploring how metadata might support important use cases for Projects. These tools can also help find identifiers for creators, contributors, research organizations, funders and publishers in your metadata. Click the button below to try them out.

[Try our tools for measuring metadata completeness and finding identifiers to make connections.](https://bit.ly/RepositoryTools)

## Data Availability

The yearly FAIRness data for 595 repositories and the completeness ranges for four use cases and for total FAIRness are [available](https://doi.org/10.5281/zenodo.20617483). History grids for 77 repositories are also available for [browsing](https://metadata-game-changers.github.io/repositoryFAIRnessTimeHistories/).
