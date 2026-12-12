<img src="assets/fieldnotes-cover.svg" width="100%" alt="Samvarthini | Security fieldnotes. DevSecOps, cloud security, and defensive engineering.">

I’m a cybersecurity undergraduate interested in two sides of the same problem: **what should stop a release, and what should raise an alert?** I build small labs that make those decisions visible and testable.

**Open to DevSecOps, DevOps, and Cloud internships.** [Browse my GitHub repositories](https://github.com/samvarthinisenthil?tab=repositories)

## What I’m building

<a href="https://github.com/samvarthinisenthil/secureship-continuous-compliance"><img src="assets/fieldnotes-secureship.svg" width="100%" alt="SecureShip field note: prevent unsafe releases with five image controls. Twelve tests passed."></a>

**[SecureShip](https://github.com/samvarthinisenthil/secureship-continuous-compliance)** · Secure CI/CD for a containerized Flask service. The first Trivy scan flagged vulnerable packages. The patched image passed five controls and the live health check. In a separate demo, CI rejected a root-configured image.

[Passing run](https://github.com/samvarthinisenthil/secureship-continuous-compliance/actions/runs/48940046339) · [Rejected demo PR](https://github.com/samvarthinisenthil/secureship-continuous-compliance/pull/1)

<a href="https://github.com/samvarthinisenthil/b1-network-anomaly-detection"><img src="assets/fieldnotes-anomaly.svg" width="100%" alt="B1 field note: investigate unusual network activity. 12 of 12 synthetic anomalies detected, with nine false positives."></a>

**[B1 Network Anomaly Detection](https://github.com/samvarthinisenthil/b1-network-anomaly-detection)** · Isolation Forest scored 156 synthetic network windows. It caught all 12 labeled anomalies and flagged nine normal windows. Those false positives are useful: they show the difference between an anomaly score and an incident.

**Also exploring:** NHI Sentinel, a prototype for reviewing service identities, permission changes, and sample runtime events.

## How I work

**Define the rule → test a passing and failing case → keep the evidence.**

- **Build:** Python, Flask, Linux, Git, Docker and GitHub Actions.
- **Validate:** Trivy image scanning, CycloneDX SBOMs and network log analysis.
- **Learning:** AWS IAM and Kubernetes fundamentals, required merge checks and signed release provenance.

[![SecureShip compliance](https://github.com/samvarthinisenthil/secureship-continuous-compliance/actions/workflows/compliance.yml/badge.svg?branch=main&event=push)](https://github.com/samvarthinisenthil/secureship-continuous-compliance/actions/workflows/compliance.yml)
[![Profile CI](https://github.com/samvarthinisenthil/samvarthinisenthil/actions/workflows/profile-ci.yml/badge.svg?branch=main)](https://github.com/samvarthinisenthil/samvarthinisenthil/actions/workflows/profile-ci.yml)

## Beyond the repo

**1st place** · V3CTOR_26 National-Level CTF  
**5th place** · Vichara Manthana 2.0 State-Level CTF  
**Training** · AWS Cloud Practitioner Essentials and Cisco Networking Basics
