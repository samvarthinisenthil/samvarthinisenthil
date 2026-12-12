<h1 align="center">Samvarthini</h1>

<p align="center">
  <img src="assets/secureship-banner.svg" alt="Samvarthini, DevSecOps and cloud portfolio: Build with evidence. Ship with confidence." width="100%">
</p>

<p align="center">
  <a href="#02--tools-ive-built"><img src="assets/badge-portfolio.svg" alt="Explore flagship project"></a>
  <a href="https://github.com/samvarthinisenthil/secureship-continuous-compliance/actions/runs/48940046339"><img src="assets/badge-evidence.svg" alt="See passing CI evidence"></a>
  <a href="https://github.com/samvarthinisenthil?tab=repositories"><img src="assets/badge-repos.svg" alt="Browse GitHub repositories"></a>
</p>

## 01 / About me

<table>
<tr>
<td width="25%" align="center"><img src="assets/about-mark.svg" alt="Samvarthini’s S monogram" width="205"></td>
<td><strong>Cybersecurity undergraduate focused on DevSecOps and Cloud.</strong><p>I build projects that make security checks repeatable. I like following a failed check back to the rule that caught it, then showing the fix and the passing run.</p><p><strong>Open to:</strong> DevSecOps, DevOps, and Cloud internships.</p></td>
</tr>
</table>

## 02 / Tools I’ve built

<a href="https://github.com/samvarthinisenthil/secureship-continuous-compliance"><img src="assets/project-secureship.svg" alt="SecureShip: 12 passing automated tests, five image controls, and a CycloneDX SBOM" width="100%"></a>

**[SecureShip: Continuous Compliance & Control Validation](https://github.com/samvarthinisenthil/secureship-continuous-compliance)** checks a containerized Flask service before release. The first scan flagged vulnerable packages. The image was patched without lowering the severity threshold. In a separate negative test, CI rejected a root-configured container.

- Build and scan the exact local Docker image. Check the user, exposed port, and health probe, and match scan evidence to the image ID.
- Generate a CycloneDX SBOM and verify a real HTTP response from the running container.
- Inspect the [passing main run](https://github.com/samvarthinisenthil/secureship-continuous-compliance/actions/runs/48940046339) and the [closed demo PR](https://github.com/samvarthinisenthil/secureship-continuous-compliance/pull/1). These runs demonstrate the CI policy, not a signed release or enforced merge protection.

`Docker` `GitHub Actions` `Python` `Flask` `Trivy`

```bash
python -m unittest discover -s tests -v
bash scripts/container-check.sh secureship:local
```

## 03 / Selected projects

<a href="https://github.com/samvarthinisenthil/b1-network-anomaly-detection"><img src="assets/project-b1.svg" alt="B1 network anomaly detection: 156 synthetic windows, 12 of 12 labeled anomalies detected, and nine false positives" width="100%"></a>

**[B1: Network Anomaly Detection](https://github.com/samvarthinisenthil/b1-network-anomaly-detection)** uses Isolation Forest to flag unusual network behavior. Tested on synthetic Zeek-format logs with Suricata alert context. Eight automated tests passed. The detection results are from the lab, not from production traffic.

`Python` `scikit-learn` `PyOD` `network logs`

**NHI Sentinel** is an identity-risk prototype. It visualizes non-human identities, permission changes, and sample runtime events, with a focus on spotting privileges that build up over time. The demo uses sample events.

`Python` `Flask` `identity and access management`

## 04 / Skills & workflow

<img src="assets/toolkit.svg" alt="Toolkit: Linux, Python, GitHub Actions, Docker, Trivy, and AWS fundamentals" width="100%">

<img src="assets/workflow.svg" alt="Workflow: define a control, run the check, inspect the evidence, fix the cause, retest" width="100%">

| Area | Tools and concepts |
| :--- | :--- |
| Delivery | Linux, Git, GitHub, GitHub Actions, Docker |
| Development | Python, Flask, SQL, unittest |
| Security | Container scanning, CycloneDX SBOMs, network log analysis, least privilege |
| Cloud and identity | AWS fundamentals, AWS IAM concepts, Kubernetes fundamentals |

## 05 / Achievements & training

- **1st place**, V3CTOR_26 National-Level CTF, October 2026.
- **5th place**, Vichara Manthana 2.0 State-Level CTF, October 2026.
- **Training:** AWS Cloud Practitioner Essentials and Cisco Networking Basics.

## 06 / Live GitHub

<a href="https://github.com/samvarthinisenthil/samvarthinisenthil/actions/workflows/profile-ci.yml"><img src="https://github.com/samvarthinisenthil/samvarthinisenthil/actions/workflows/profile-ci.yml/badge.svg?branch=main" alt="Live badge: GitHub profile checks"></a>
<a href="https://github.com/samvarthinisenthil/secureship-continuous-compliance/actions/workflows/compliance.yml"><img src="https://github.com/samvarthinisenthil/secureship-continuous-compliance/actions/workflows/compliance.yml/badge.svg?branch=main&amp;event=push" alt="Live badge: SecureShip main branch compliance"></a>

[SecureShip workflow runs](https://github.com/samvarthinisenthil/secureship-continuous-compliance/actions) · [B1 workflow runs](https://github.com/samvarthinisenthil/b1-network-anomaly-detection/actions) · [GitHub activity](https://github.com/samvarthinisenthil?tab=overview)

The strip below illustrates the delivery pipeline. The badges above link to real GitHub Actions workflows and update as GitHub runs them.

<img src="assets/pipeline-motion.svg" alt="Animated pipeline: test, scan, validate, and report" width="100%">

## 07 / Let’s connect

<a href="https://github.com/samvarthinisenthil?tab=repositories"><img src="assets/footer.svg" alt="Explore my DevSecOps projects" width="100%"></a>

Interested in **secure CI/CD, cloud security, or internship collaboration**? Start with [my public repositories](https://github.com/samvarthinisenthil?tab=repositories).
