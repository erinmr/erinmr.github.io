---
title: "2021 FAIR Island Annual Report"
date: "2022-01-21"
permalink: "/2022/01/2021-fair-island-annual-report/"
categories: ["blog", "fair-island"]
summary: "At the beginning of 2022 we published our first annual report for the FAIR Island Project."
original_url: "https://fairisland.org/2022/01/21/2021-fair-island-annual-report/"
license: "CC BY 4.0"
changes: "Images copied to this site (large ones resized). Some link query parameters removed."
---

*Cross-posted from the [FAIR Island Project blog](https://fairisland.org/2022/01/21/2021-fair-island-annual-report/).*

At the beginning of 2022 we published our first annual report for the FAIR Island Project. Through a community-oriented, open approach, the FAIR Island Project advanced social and technological infrastructure for place-based open science. In the section below, the project objectives, accomplishments through December 2021 and next steps are described:

- *Develop and iterate on an exemplar place-based data policy. In Year 1, create and adopt a place-based data policy for Tetiaroa, iterate on it, and have 90% of research groups agree to abide by it. Then, create a generalized data policy for other field stations to adapt and adopt. The Project will support adoption by additional sites by the end of this EAGER.*

The FAIR Island data policy was developed based on Tetiaroa and generalized to be a place-based data policy for the FAIR Island Infrastructure Imaginary. Community input was solicited from the University of California Natural Reserve System (UCNRS), the 4Site Data Management Working Group, Tetiaroa researchers and at conferences including the Research Data Alliance plenaries and GO-FAIR-US. In addition, review was sought from legal experts, data experts and the policy was evaluated by FAIRsFAIR, as part of their [Policy Enhancement Support Programme](https://www.fairsfair.eu/form/open-call-policy-enhancement-support).

Outputs:

- [Draft Tetiaroa Data Policy](https://docs.google.com/document/d/1ntxFLD8FJNLeYqUI7UG8tW6L1s4KB9_a/edit)
- [FAIRsFAIR evaluation of Tetiaroa Policy](https://docs.google.com/document/d/1ntxFLD8FJNLeYqUI7UG8tW6L1s4KB9_a/edit)
- [FAIR Island Data Policy v0.0.0](https://zenodo.org/record/5781442) published to Zenodo

Next Steps: We hope that the Tetiaroa Society will adopt the draft Tetiaroa Data Policy. Beyond Tetiaroa, Santa Cruz Island Director, Jay Reti, has also expressed interest in using the data policy for Santa Cruz Island, a UCNRS field station. A second site using a version of the data policy would move our overall objective forward.

- *Adapt, test, and prove the capabilities of networked data management plans (DMPs) for field stations: Networked DMPs integrate and leverage a range of existing tools and platforms. Adapted for place-based research, they will be utilized for research projects, with Tetiaroa as the use case, as a key way to track provenance, attribution, compliance, deposit, and publication of all data collected at research sites. In Year 2, the Project will expand the use of networked DMPs to additional field sites.*

The DMPTool is a critical component of the FAIR Island infrastructure. The DMPTool template for Tetiaroa was developed based on input from the FAIR Island Team; Tetiaroa Science Director, Neil Davies; and researchers coming to Tetiaroa. An initial DMP has been started for a few projects.

The Tetiaroa Ecostation uses the UCNRS Reserve Application Management System (RAMS). The CDL DMPTool Team completed the integration between RAMS and DMPTool. Upon submitting a research application to Tetiaroa, information from RAMS (such as the project abstract and collaboration details) is sent to the DMPTool via an API. This data transfer automatically creates a new DMP from the Tetiaroa Society template. The applicant is then notified via email that they must complete their DMP before their application is approved. After testing this summer, this integration supported all new applications effective October 2021.

After testing this summer, this integration supported all new applications effective October 2021.

Output:

- [Tetiaroa DMP Template](https://dmptool.org/plans) (Will need to login to DMPTool)
- [DMP Hub published page for Moorea Biocode project](https://dmphub.cdlib.org/dmps/doi:10.48321/D1F88S)

Next Steps: As we operationalize the Data Policy and DMP requirement at Tetiaroa Ecostation, applications will not be approved until the research team completes a DMP. We need to support researchers filling out the DMP and iterate the DMP based on feedback. DMPTool completed another integration with RSpace to link lab notebooks with DMPs and is planning to integrate [Protocols.io](https://www.protocols.io/) into DMPTool. In 2022, DMPTool is planning to add functionality that will make it possible to upload existing DMPs.

- *Demonstrate the benefits of FAIR data policies and workflows to all stakeholders for the field station. Through the use of persistent identifiers, networked DMPs will lessen the administrative burden on field stations, as well as researchers and grant administrators. The Project will visualize a PID Graph (Cousijn et al. 2021) specific to Tetiaroa research to quantify the connectivity of researchers, organizations and research outputs and to show this change over time.*

This year saw exciting steps forward for networked DMPs and built on a prior EAGER that CDL received. DMPTool includes space to identify ORCIDs for people and RORs. The Tetiaroa DMP Template also includes a reference to the ROR for the field station. The DMPTool now mints DOIs for published DMPs. Another responsive development from DMPTool, based on our experience, was to make it possible to link DOIs from outputs like articles, datasets and software to a published DMP.

Outputs: With the above functionality, we did a retrospective [DMP for the Moorea Biocode project](https://dmphub.cdlib.org/dmps/doi:10.48321/D1F88S). We were then able to search and identify research outputs from the project and link them to the DMP. Finally, we used DataCite’s PIDGraph notebooks to draw our first PIDGraph.Figure 1 shows the evolution at the start with no outputs, and then the second and third images show articles and datasets as they are added.

![](/assets/xposts/lh6.googleusercontent.com/8hQnFAt7ZBL4_-hJeLZL3Nl7oS8og7NF2pkxR4rUYoUASmLmg-yDcfEJs7ButEkvutTI5g1xuMgsrttcfwqPFd0haQHoK4mmWCqRhq4nAioQwuxTw6WZ5wBJnr_0yfI4ZG3FRnIWUtSYLJnEqg.png)

Figure 1: PIDGraph for Moorea Biocode Project ([Robinson, et al., 2021](https://doi.org/10.5281/zenodo.6347677))

Next Steps: The PIDGraph in Figure 1 centers a single project, the Moorea Biocode project, with the purple dot as a DMP DOI. Moving forward, we are working with DataCite to include RORs in DMP metadata. Utilizing RORs for field station identifiers, will allow us to draw an additional PIDGraph where the middle dot is a field station and the connections will be related projects (DMP DOIs). This view will provide one way to visualize the scientific impact a field station has. We are also working with DataCite to utilize the DataCite Commons page for facilities as a dashboard for field stations ([Gump Example](https://commons.datacite.org/ror.org/04sk0et52))

- *Cultivate a place-based data management community through the Research Data Alliance. As indicated above, the FAIR Island Project is not unique to one site, but has broad applicability in place-based research at field stations, marine labs, LTER sites, and beyond. The Project workflows and tools will be available for use by all research facilities, initially expanding (beta phase) in California and the Pacific Islands (see below). In addition, the Project will share, request feedback and co-create this work openly, using RDA to increase the reach and adoption of these products.*

**This Project has shared work at several meetings in the last two years including:

- [RDA - Nov 2020](https://docs.google.com/presentation/d/1tLM2rllHWPs4dI4H-SBNbxMMCJ5hZRpJR7vICQAAHng/edit)
- [PIDapalooza 2021](https://docs.google.com/presentation/d/14bve0uNFnUE34B4wd_kFi47sQ_0Wh_FiisBy0aq4ClI/edit)
- [GOFAIR US WIPS/CHIPS, Feb 2021](https://docs.google.com/presentation/d/1HFfliFNP3noK_xE_aBC6PnK2BSEJHHv4H4T1uYwZIPI/edit)
- RDA BoF session on Place-based research, April 2021 - [Agenda](https://docs.google.com/document/d/1IkSB4cLm-peHlIWW2jLYiPr2ZBNFExrJNS0bH1sLdVo/edit) - [Slides](https://drive.google.com/drive/u/0/folders/1I9mk2x1HvkjCYGOWe6fegIDIBP-Iovmx)
- [UCNRS Meeting, May 2021](https://docs.google.com/presentation/d/1ljm6bs7xPayIU8ZR8gUhzI651eSXojXEQc3Fpp1QyRE/edit)
- [RDA-US Webinar, August 2021](https://www.rd-alliance.org/fair-island-webinar-Aug2021)
- [DataCite Community Call, September 2021](https://docs.google.com/presentation/d/1hLrys_IjwsoS9enllRIxxDLdk35su_vX9XTI7-3Ma_w/edit)
- [UC Libraries Forum, October 2021](https://docs.google.com/presentation/d/1IHJG0Z6BGsr8lUI73d6QOyqh6ewXI9bTXPTik5YSoGE/edit)
- [Public Access Colloquim, December 2021](https://docs.google.com/presentation/d/103h2M5kOcE1OakTi7BQKBa6zq7ftRhwXoGuedkeIMd8/edit) ([Agenda](https://docs.google.com/document/d/1TiJ2foIx5pgFInmh3GSXtSXHovcAU758cM5g5yT2Rmo/edit))

**Advisory Group**

In December 2021, we invited three additional field station-related staff to participate in the FAIR Island Advisory Group. The advisory group includes: Dr. Neil Davies, Tetiaroa Society Science Director; Dr. Corinna Gries, co-PI of the Environmental Data Initiative; Dr. Jay Reti, Santa Cruz Island Reserve Director; and Dr. Nicholas Wolff, The Nature Conservancy.

Next Steps: Through this outreach, we expect to expand to other sites, including the Gump field station on Moorea, and to continue to engage with our Advisory group to both iterate on the infrastructure and grow the adoption across other field stations.

**Full Report and Citation on Zenodo**

This report was published to Zenodo and should be cited as:

Robinson, Erin, Chodacki, John, Davies, Neil, Praetzellis, Maria, Nancarrow, Catherine, Buys, Matthew, Garza, Kristian, & Wimalaratne, Sarala. (2022). *2021 FAIR Island Annual Report (1.0)*. Zenodo. https://doi.org/10.5281/zenodo.6536701
