---
title: "DataCite Project Use Cases"
date: "2026-02-15"
permalink: "/2026/02/datacite-project-use-cases/"
categories: ["blog", "mgc"]
summary: "DataCite provides some rich capabilites for supporting three important project metadata use cases: Project Teams, Project Items, and Project Relations. Almost 70 repositories are taking advantage of these capabilities and their metadata provide a corpus that can be used to describe how they are usin"
original_url: "https://metadatagamechangers.com/blog/2026/2/13/datacite-project-use-cases"
license: "CC BY 4.0"
changes: "Images copied to this site (large ones resized). Tables reformatted."
---

*Cross-posted from the [Metadata Game Changers blog](https://metadatagamechangers.com/blog/2026/2/13/datacite-project-use-cases).*

## Ted Habermann and Erin Robinson, Metadata Game Changers

Cite this blog as Habermann, T. and Robinson, E. (2026). DataCite Project Use Cases. Front Matter. https://doi.org/10.59350/49wm0-n8797

Repository managers have been using DataCite metadata to describe projects since at least 2017. When I took a look at how they were doing this during [July 2024](https://doi.org/10.59350/ejd15-gvd72), finding projects was a bit tricky because it could only be done by searching the free-text resourceType element for “project”. It turned out that resourceTypes that ended with “*roject” seemed to be a reasonable sample and that was the sample used in that work.

It has now been a year since DataCite added “project” to the [resourceTypeGeneral vocabulary](https://datacite-metadata-schema.readthedocs.io/en/4.6/appendices/appendix-1/resourceTypeGeneral/), making projects a first class citizen in DataCite metadata and making it possible to unambiguously identify them in the API by adding resource-type-id=project to the query. Many projects created before this addition have “Project” in the free text resourceType element and either “Other” or “Text” in resourceTypeGeneral. These are also retrieved using this API query, allowing projects to be found before repositories update their metadata to reflect the new resourceTypeGeneral.

Repositories already using DataCite for projects make up a corpus that can be used to help understand project use cases and how metadata are being used to address them. In this blog we address three use cases that came up in [community discussions](https://doi.org/10.5438/gjrv-9390): Project Teams, Project Items, and Project Relations. We first develop an understanding of how these use cases are currently being addressed and then we introduce a tool for exploring specifics of how specific repositories are using DataCite to describe projects and to track progress your repository is making using this new capability.

## Repositories With Projects

The first step in the analysis is to find the repositories that are already taking advantage of the project resource type in DataCite metadata. These can be identified using the API query: [https://api.datacite.org/dois?resource-type-id=project](https://api.datacite.org/dois?resource-type-id=project) which returns just over 100,000 records from sixty-eight different repositories. The repositories with more than ten project records are listed in Table 1. Forty-nine other repositories currently have less than ten project records. The Open Science Framework at the Center For Open Science has the most project records (104,976) while sixty-seven other repositories have a total of 1187 project records.

| Repository Name (ID) | # Records |
| --- | --- |
| Open Science Framework (cos.osf) | 104976 |
| The University of Notre Dame Australia (ardcx.raid-ygcuhh) | 212 |
| George Mason University (gmu.ulibry) | 164 |
| Australian Institute of Marine Science - eAtlas (uuag.xxnipc) | 143 |
| iPlaces (sjyq.omytlw) | 108 |
| Centre de Recherche en Epidémiologie et StatistiqueS - UNIVERSITE PARIS CITE (cress.prod) | 104 |
| ROR Registry and Hub (hxhf.leuvzx) | 66 |
| Resilient Landscapes Hub - National Environmental Science Program (uuag.loinmf) | 56 |
| mVedra (bzsd.ohkbvk) | 41 |
| UNC Libraries (gdcc.odum-library) | 29 |
| Institute of Marine and Antarctic Studies - University of Tasmania (uuag.tmnpaz) | 25 |
| GreyNet International (delft.greynet) | 24 |
| FWS DOI Tool Production Environment (usgs.fws) | 20 |
| JuSER Publikationsportal (fzj.juser) | 20 |
| University of Idaho / Library (nkn.uilib) | 20 |
| Sustainable Communities and Waste Hub - National Environmental Science Program (uuag.pqpvig) | 19 |
| Libra (uva.libra) | 15 |
| Climate Systems Hub - National Environmental Science Program (uuag.bwwfiu) | 15 |
| Metadata Game Changers (sjyq.oozvia) | 13 |

Table 1. Repositories with more than 10 project metadata records and count of projects.

[Try an interactive notebook for understanding your project metadata or some from one of the repositories in Table 1.](https://bit.ly/ProjectMetadataUseCases)

## Project Team Use Case

The DataCite metadata schema includes people/organizations as creators and contributors. Creator is a required element, so it occurs in all records. Contributors can have one of [twenty-three roles](https://datacite-metadata-schema.readthedocs.io/en/4.6/appendices/appendix-1/contributorType/). Several of these, projectLeader, projectManager, and projectMember, are specific to projects. Others can be used for projects and other resource types.

Table 2 shows the contributor roles that occur in DataCite projects. The two most common roles are related to infrastructure and DOIs instead of to people and organizations. The most common role, HostingInstitution, is the “organisation allowing the resource to be available on the internet”. Most of the HostingInstitutions in these records are for projects from the Center for Open Science.

| Contributor Type | Count | Contributor Type | Count |
| --- | --- | --- | --- |
| HostingInstitution | 105,630 | ProjectMember | 108 |
| RegistrationAgency | 488 | ProjectLeader | 41 |
| Other | 356 | ContactPerson | 10 |
| DataManager | 173 | Producer | 6 |
| Researcher | 155 | WorkPackageLeader | 5 |
| RelatedPerson | 125 | Editor | 3 |
| Sponsor | 118 | ProjectManager | 1 |

Table 2. Contributor roles in DataCite projects.

A RegistrationAgency is an institution/organisation officially appointed by a Registration Authority to handle specific tasks within a defined area of responsibility. DataCite is a Registration Agency for the International DOI Foundation (IDF) and, as such, is responsible for minting DOIs for the vast majority of DataCite repositories. The most common registration agency after DataCite is the Smithsonian Institution, referenced from the Chandra (X-ray Observatory) Data Archive. The Registration Agency in these project metadata records is the Australian Research Data Commons (ARDC) that currently mints Research Activity IDs (RAiDs) for several Australian organizations. Many RAiD metadata elements are compatible with the DataCite schema and they are in metadata registered as a DataCite DOI through the [ARDC/DataCite partnership](https://datacite.org/blog/datacite-ardc-announce-partnership-to-deliver-the-raid-service/).

Seven hundred and forty-six of the contributor types in these metadata are related to people of organizations in one of eleven roles with DataManager, Researcher, RelatedPerson, Sponsor, and ProjectMember occurring over 100 times. Three hundred and fifty-six contributors have the type “Other”, indicating contributions not covered by the current vocabulary.

## Related Research Objects Use Cases

Connecting related research outputs and other kinds of objects is another important use case for project metadata. The DataCite metadata schema identifies related objects using relatedIdentifiers for objects with identifiers and relatedItems for objects that do not have identifiers. More detail is provided using one of [thirty-eight relationTypes](https://datacite-metadata-schema.readthedocs.io/en/4.6/appendices/appendix-1/relationType/) and the resource type of the related item is indicated using the DataCite [resourceTypeGeneral vocabulary](https://datacite-metadata-schema.readthedocs.io/en/4.6/appendices/appendix-1/resourceTypeGeneral/).

Nineteen of sixty-seven (28%) repositories with projects include some related identifiers in their metadata. Table 3 shows the relations and resourceTypes used. The types are optional and “None” indicates they are missing.

| Relation Type | Resource Type | Count | Total |
| --- | --- | --- | --- |
| HasPart | None | 29,256 | 29,879 |
| | PhysicalObject | 515 | |
| | Text | 69 | |
| | Dataset | 17 | |
| | JournalArticle | 10 | |
| | Audiovisual | 4 | |
| | ConferencePaper | 4 | |
| | OutputmanagementPlan | 1 | |
| | ComputationalNotebook | 1 | |
| | Book | 1 | |
| HasVersion | None | 18,629 | 18,630 |
| | Project | 1 | |
| IsSupplementTo | None | 11,759 | 11,759 |
| References | None | 4,534 | 4,543 |
| | PhysicalObject | 4 | |
| | Award | 3 | |
| | Text | 1 | |
| | Event | 1 | |
| IsPartOf | Project | 275 | 396 |
| | JournalArticle | 99 | |
| | None | 21 | |
| | Event | 1 | |
| IsDocumentedBy | Other | 247 | 273 |
| | OutputManagementPlan | 14 | |
| | Workflow | 21 | |
| | None | 2 | |
| | Text | 1 | |
| IsReferencedBy | Report | 37 | 94 |
| | Dataset | 33 | |
| | Other | 21 | |
| | JournalArticle | 7 | |
| | Audiovisual | 4 | |
| | OutputManagementPlan | 2 | |
| | Standard | 1 | |
| | Collection | 1 | |
| IsVersionOf | None | 86 | 87 |
| | Project | 1 | |
| IsVariantFormOf | None | 20 | |
| IsSupplementedBy | None | 7 | 9 |
| | Text | 2 | |
| IsIdenticalTo | None | 8 | 8 |
| IsCitedBy | JournalArticle | 5 | 6 |
| | BookChapter | 1 | |
| IsDerivedFrom | Project | 4 | 4 |
| IsSourceOf | Project | 3 | 3 |
| IsObsoletedBy | None | 2 | 2 |
| Continues | Project | 2 | 2 |
| Obsoletes | Project | 2 | 2 |
| Describes | Project | 1 | 1 |
| IsPublishedIn | JournalArticle | 1 | 1 |

Table 3. Related identifier relations and types for projects in 18 repositories.

The DataCite relation types are generally “two-sided”, describing relations between the source resource (A) and the related resource (B). The most common existing relation type for projects, HasPart, means that the project A includes part B. It has been used to identify many different types of objects that are parts of projects. The most common is Physical Objects with over 500 included in a single project. These are samples collected as part of the [ARMS for Biodiversity Baselines in Polynesie Francaise](https://doi.org/10.17913/f3/100501.31069) project at the [Tetiaroa Society Ecostation](https://ror.org/04p8xrf95). Related identifiers in DataCite can be one of many types. These physicalObjects are identified by Archival Resource Keys (ARKs).

The reciprocal relation, IsPartOf, is used with the resource type Project to define a hierarchy of projects and sub-projects, i.e. project A is part of project B. This relation type occurs 275 times. In 99 cases projects are shown to be part of journal articles. It is not clear what this relation means in practice.

The versioning relation types, HasVersion and IsVersionOf, are also quite common, but do not include types for the related items. In all, eight relation types are used to describe connections between multiple projects.

The counts in Table 2 show that [The Open Science Framework](https://www.cos.io/) (OSF) has far more project records than the rest of DataCite combined, so overall counts of metadata element values reflect behavior of OSF rather than general behavior across multiple repositories. The number of repositories that are using these relations also provide insights. Table 4 shows the number of repositories using each relation type.

| Relation Type | # Repositories | Relation Type | # Repositories |
| --- | --- | --- | --- |
| IsPartOf | 9 | IsSupplementTo | 2 |
| IsDocumentedBy | 8 | Obsoletes | 2 |
| IsReferencedBy | 7 | IsCitedBy | 1 |
| HasPart | 4 | IsObsoletedBy | 1 |
| References | 4 | IsPublishedIn | 1 |
| Continues | 2 | IsSourceOf | 1 |
| HasVersion | 2 | IsVersionOf | 1 |
| IsContinuedBy | 2 | | |

Table 4. Number of repositories using relation types in project metadata.

## Metadata Game Changers Project Use Cases

The DataCite metadata schema includes over sixty elements that can be used to address many metadata use cases beyond the identify and cite use case DataCite was initially designed for. Four of these use cases: FAIR Text, FAIR Identifiers, FAIR Connections, and FAIR Contacts, have been used to provide insights into metadata completeness for over 3,000 DataCite repositories and to identify repository with exceptional metadata for these use cases ([bright spots](https://doi.org/10.59350/v2may-69s52)). This approach serves the goal of improving metadata FAIRness as defined by these use cases.

Using DataCite metadata for projects is still relatively new and the community is still exploring how to do it effectively. The differences in metadata content illustrated above reflects this experimentation. The approach used for quantitatively characterizing metadata FAIRness can be used to understand how repositories are using project metadata.

The first step in this process is to define the metadata elements that might be used to address particular use cases. The data described above provides an empirical foundation for three use cases:

· Project Teams includes creators, contributors, and funders with identifiers and specific contributor types that are observed in existing project metadata (Table 2). Temporal coverage is also included here.

· Project Items includes types of resources that have been connected to existing projects (Table 3).

· Project Relations are the relation types that have been used to connect items to existing projects (Table 3).

The specific documentation concepts in each use case are listed in Table 5. These concepts exist in many metadata dialects and are mapped to specific metadata elements for analysis.

| Use Case | Documentation Concepts |
| --- | --- |
| Project Team | Author, Author Type, Author Identifier, Author Identifier Type, Author Affiliation, Author Affiliation Identifier, Author Affiliation Identifier Type, Contributor Name, Contributor Identifier, Contributor Identifier Type, Contributor Affiliation, Contributor Affiliation Identifier, Temporal Extent, Funder Name, Funder Identifier, ContactPerson, DataManager, Editor, HostingInstitution, Other, Producer, ProjectLeader, ProjectManager, ProjectMember, RegistrationAgency, RelatedPerson, Researcher, Sponsor, WorkPackageLeader |
| Project Items | Audiovisual, Award, Book, BookChapter, Collection, ComputationalNotebook, ConferencePaper, ConferenceProceeding, Dataset, Event, JournalArticle, Other, OutputManagementPlan, PhysicalObject, Report, Software, Standard, Text, Workflow |
| Project Relations | Related Identifier, Related Identifier Type, Relation Type, Related Item Type, Continues, Describes, HasPart, HasVersion, IsCitedBy, IsContinuedBy, IsDerivedFrom, IsDocumentedBy, IsIdenticalTo, IsObsoletedBy, IsPartOf, IsPublishedIn, IsReferencedBy, IsSourceOf, IsSupplementedBy, IsSupplementTo, IsVariantFormOf, IsVersionOf, Obsoletes, References |

Table 5. Documentation concepts included in three project use cases. These concepts all map to DataCite metadata elements for analysis.

These use cases differ from the FAIR Use Cases because of differences between projects across multiple organizations. For example, Metadata Game Changers has thirteen projects and 85% of those have related Text items while only 15% have related Journal Articles. This reflects the fact that we generally focus on blogs to describe and share our project work rather than journal articles. It is interesting to note that our projects are the only ones across all of DataCite that include related ComputationalNotebooks, another way that we share capabilities with our community.

Keeping this in mind, repositories with high numbers in these use cases are good examples of the project description capabilities that the DataCite metadata schema offers. It is not surprising, therefore, that the highest utilization of the schema comes from a project record developed by DataCite for the [FAIR Workflows Project](https://commons.datacite.org/doi.org/10.60581/zaev-6p15).

Figure 1 shows the Project Team use case for the thirteen Metadata Game Changer Projects. Most of the right side of the plot shows people or organizations as Authors or Contributors to our projects. It indicates that 100% of our projects have team members with identifiers (ORCIDs), affiliations, and affiliation identifiers (RORs). Near the bottom of the Figure we can see that all of our projects have funders identified, also with identifiers. The rest of the Figure shows team member roles identified by contributor types. We have contacts (on the right), project leaders, members, researchers, and sponsors. Finally, we have described the temporal extents of many of our projects using the “Coverage” date type.

![](/assets/xposts/images.squarespace-cdn.com/content/v1/52ffa419e4b05b374032e6d9/0ae1abd7-0770-47f3-8abf-61d1ae1a1d33/projectTeams.png)

*Figure 1. The Project Items use case for the Metadata Game Changers Projects demonstrates the capabilities of the DataCite metadata Schema for tracking the kinds of items that are connected to projects.*

**Figure 2** shows the Project Items use case for the Metadata Game Changers projects. As mentioned earlier, most of or project outputs (85%) are shared as blog posts with Text resource types, although there are also a few journal articles and audiovisuals, i.e. recordings of talks. We also have recently developed and shared computationalNotebooks (see below) for a few projects.

![](/assets/xposts/images.squarespace-cdn.com/content/v1/52ffa419e4b05b374032e6d9/96dc75f3-9edd-44a8-bcd6-9b10a23de0c6/projectItems.png)

*Figure 1. The Project Items use case for the Metadata Game Changers Projects demonstrates the capabilities of the DataCite metadata Schema for tracking the kinds of items that are connected to projects.*

Figure 3. shows the Project Relations use case for the Metadata Game Changers projects. Most of our related items have very complete metadata shown in the upper left part of the plot, i.e. identifiers with types, resource item types, and relation types, we currently use the simple approach of HasPart for most of the relations although one of our projects, an ORCID project with NCAR, has multiple versions.

![](/assets/xposts/images.squarespace-cdn.com/content/v1/52ffa419e4b05b374032e6d9/b91a259f-6b17-49b7-bfbb-11bb15722869/projectRelations.png)

*Figure 3. The Project Relations use case for the Metadata Game Changers Projects demonstrates the capabilities of the DataCite metadata Schema for tracking the relation types for items that are connected to projects.*

## Your Project Metadata

These Figures show many current capabilities for describing projects using the DataCite Metadata Schema and the status of the Metadata Game Changers project metadata with respect to those capabilities. If you are a DataCite member thinking about using DataCite metadata to describe your projects, the use cases show over 70 existing metadata elements that can help you achieve those goals.

[Try an interactive notebook for understanding your project metadata or some from one of the repositories in Table 1.](https://bit.ly/ProjectMetadataUseCases)

If you are one of the 68 DataCite repositories that already have project metadata, you can use this [notebook](https://bit.ly/ProjectMetadataUseCases) to explore your existing projects to identify successes and to snapshot the current state before making improvements. Once those improvements are made, comparing subsequent plots helps demonstrate your utilization of existing capabilities and increased return on your DataCite investment.

This approach to exploring project metadata is exploratory at present and we hope you find it helpful. Suggestions for improvements and questions aboput appying this approach as an aid to developing project metadata are welcome.
