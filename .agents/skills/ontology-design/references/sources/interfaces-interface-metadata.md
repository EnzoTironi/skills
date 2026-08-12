<!-- source: https://www.palantir.com/docs/foundry/interfaces/interface-metadata/ -->

# Interfaces • Metadata reference • Palantir

Interfaces • Metadata reference • Palantir Search Palantir Documentation Documentation
Apollo
Gotham

Search documentation Search karat +
K
API Reference ↗ Send feedback en en jp kr zh AB XY AB XY AB XY AB XY AB XY AB XY AB XY Capabilities AI Platform (AIP)
Data connectivity & integration
Model connectivity & development
Ontology building
Developer toolchain
Use case development
Observability
Analytics
Product delivery
Security & governance
Management & enablement

Getting started
Architecture center
Platform updates Announcements
Release notes

Ontology building Interfaces Metadata reference Metadata reference

An interface is represented in the Ontology by the following metadata:


RID: An automatically generated unique identifier for every resource in Palantir. An interface’s RID will be referenced in error messages across the platform.

Icon: A picture and color used as a visual identifier that will appear in applications when a user views this interface. Interfaces have dashed lines around their icons to visually distinguish them from object type icons. For example, the building icon surrounded by dashed lines may be used to depict the Facility interface.

Display name: The name shown to anyone accessing this interface in user applications. For example, the display name for the Facility interface may be "Facility".

Description: Explanatory text about the interface that anyone can read in user applications. For example, the description of the Facility interface may be "An abstract object type interface for representing airline facilities".

API name: The name used when referring to the interface programmatically in code. For example, the API name of the Facility interface may be facility .

Status: A signal to users and Ontology builders about where in the development process the interface stands. It can be active , experimental , example , or deprecated . By default, the Facility interface will have the experimental status. Learn more about statuses .

Searchable: A boolean value that specifies whether the interface is searchable. Searchable interfaces enable users to load or search all objects of the interface at once. Searchable interfaces are limited to 50 implementing object types, whereas non-searchable interfaces are limited to 1,000. By default, the Facility interface will be searchable.

← PREVIOUS Extend an interface NEXT Ontology design: Best practices → © 2026 Palantir Technologies Inc. All rights reserved.
Cookies Statement ↗ Privacy Statement ↗ Terms of Use ↗ Cookie Settings