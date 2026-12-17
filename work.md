# Benjamin Scott
Senior Technical Writer at Red Hat · Buffalo, NY

I used to run OpenShift clusters. Now I write the installation guides.

At the University at Buffalo, I deployed and supported OpenShift 3 and 4. At Red Hat, I’ve led installation documentation for every OpenShift Container Platform release since 4.16 and served a rotation leading six writers. These are four decisions behind the published work.

## When an example looks like a requirement
Technical editing / VMware vSphere

A cluster administrator opening our sample `install-config.yaml` could reasonably assume that every setting in the file belonged in their configuration. The sample had grown into a second parameter reference.

I simplified the examples for both installer-provisioned and user-provisioned infrastructure. I kept the structure of the YAML visible and pointed readers to the parameter table for the full set of options.

That split gave each part of the guide a clear job. A reader starting a file needs to see how the pieces fit together. A reader deciding whether to override a default needs the reference. It also gave writers fewer installation-specific conditions to maintain in the sample.

[Review the vSphere changes · #108937](https://github.com/openshift/openshift-docs/pull/108937/files)

## Finding missing tasks across the OpenShift guides
Information architecture / Jobs to Be Done

Red Hat’s documentation team identified and categorized the tasks customers needed to complete. I led implementation of that structure across the OpenShift guides and built reusable Claude Code skills for other writers working on the migration.

In one audit, I compared 1,226 entries with 929 existing task maps. A map groups the topics a reader needs for a particular job. I found 1,143 entries already covered, five spreadsheet headings and 78 entries without maps.

I added 41 maps across eight categories where we had material to support them. Of the remaining 37 entries, 24 lacked source material and 13 duplicated existing maps or resolved to no usable topics. Creating empty destinations would have obscured the gaps.

One decision illustrates the work. An administrator removing the OpenShift Update Service from a disconnected cluster has a different goal from someone using it to update a cluster. I gave removal its own entry point and reused the existing procedure.

[Read the coverage audit · #120660](https://github.com/openshift/openshift-docs/pull/120660)
[See the disconnected cluster example · #120926](https://github.com/openshift/openshift-docs/pull/120926)
[Explore the installation maps · #120554](https://github.com/openshift/openshift-docs/pull/120554)

## Reworking a Google Cloud installation from network to control plane
Procedural writing / OpenShift 4.22

The Google Cloud installation guide used Deployment Manager. For administrators provisioning their own infrastructure, I rewrote the affected procedures around Infrastructure Manager and Terraform.

A reader following the guide has to carry configuration choices from one step into the next. I started with shared variables, paired the network and load balancer procedures with their templates, then covered DNS, firewall rules and permissions before moving on to the bootstrap and control plane machines.

The pull request pairs the instructions with the Terraform files so reviewers can compare what the guide asks an administrator to do with what each template creates.

[Inspect the procedures and templates · #110542](https://github.com/openshift/openshift-docs/pull/110542/files)

## Changing a product name across release branches
Docs as code / AsciiDoc and Claude Code

Google Cloud Platform appeared in our guides as a full name, an abbreviation and a first mention that combined both. Replacing every occurrence with the same string would have erased those distinctions.

I used Claude Code to apply context-sensitive changes across hundreds of files. In the AsciiDoc source, I mapped first mentions to `{gcp-first}`, full names to `{gcp-full}` and abbreviations to `{gcp-short}`. Writers could then update the wording centrally while preserving each reference’s purpose.

I also used Claude Code to help backport the changes to release branches going back to OpenShift 4.12. That saved me the repetitive work of handling each cherry-pick by hand.

[Review the substitution rules · #101036](https://github.com/openshift/openshift-docs/pull/101036)
