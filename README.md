# Evolving Ltd — DevOps Transformation Project

## 1. Project Overview

This project focuses on transforming the software delivery process for Evolving Ltd through the introduction of DevOps practices, automation and improved operational management.

The project aims to improve the consistency, reliability, security and efficiency of deploying and maintaining Evolving Ltd's web-based customer service application.

The proposed solution will introduce a more structured development and deployment workflow using version control, automated testing, containerisation, infrastructure automation and continuous integration/continuous deployment (CI/CD).

## 2. Client Problem

Evolving Ltd currently experiences several challenges within its software development and operational processes:

- Inconsistent development environments and software dependencies.
- Differences between development, testing and production configurations.
- Manual application deployment processes.
- Limited automated testing before deployment.
- Configuration inconsistencies that can introduce errors and delays.
- Limited centralised logging, monitoring and alerting.
- Risks associated with shared administrative credentials and insecure secret management.
- Limited ability to recover quickly from unsuccessful deployments.

These issues can affect deployment speed, reliability, security and the maintainability of the application.

## 3. Project Aim

The aim of this project is to design and implement a proportionate DevOps solution that improves application delivery through automation, repeatable configuration, testing, monitoring and reliable deployment practices.

## 4. Proposed Technology Stack

The technologies below are proposed for the project. Their implementation status will be updated as the project progresses.

| Technology | Purpose |
|---|---|
| Git | Version control and change tracking |
| GitHub | Shared repository, collaboration and code review |
| Jenkins | CI/CD pipeline automation |
| Docker | Application containerisation and environment consistency |
| Terraform | Infrastructure provisioning using Infrastructure as Code |
| Ansible | Configuration management and server setup |
| Linux | Application and automation environment |
| Automated testing | Validate application functionality and changes |

## 5. Application

The project will use Evolving Ltd's web-based customer service application.

**Application source code:** To be added to this repository.

**Programming language:** To be confirmed.

**Framework:** To be confirmed.

**Dependencies:** To be documented once the application source code is added.

**Database:** To be confirmed, if applicable.

The application will be integrated with the team's proposed DevOps workflow to support automated building, testing and deployment.

## 6. Repository Structure

The repository will be organised as the project develops. The proposed structure is:

```text
evolving-devops-project/
│
├── app/
│   └── Application source code
│
├── tests/
│   └── Automated tests
│
├── docker/
│   └── Docker configuration
│
├── infrastructure/
│   └── Terraform files
│
├── configuration/
│   └── Ansible playbooks
│
├── Jenkinsfile
│
├── README.md
│
└── .gitignore
```

The structure may be adjusted to suit the application's actual framework and the team's implementation.

## 7. Proposed DevOps Workflow

The proposed delivery workflow is:

1. Developers create changes using feature branches.
2. Changes are committed to Git.
3. Pull requests are created for review.
4. Reviewed changes are merged into the shared repository.
5. Jenkins retrieves the latest source code.
6. The application is built.
7. Automated tests are executed.
8. The application is packaged using Docker.
9. The application is deployed to the test environment.
10. Post-deployment checks verify that the application is functioning.
11. Deployment results are recorded and reviewed.

The workflow aims to improve traceability, quality assurance and repeatability while reducing manual intervention.

## 8. Infrastructure as Code and Configuration Management

Infrastructure and configuration will be managed through version-controlled definitions where practical.

Terraform is proposed to define and provision infrastructure, while Ansible is proposed to configure servers and install the required software and dependencies.

The use of Infrastructure as Code aims to reduce configuration differences between environments and make infrastructure changes more repeatable and traceable.

## 9. Testing and Quality Assurance

Testing will be introduced into the development and deployment workflow to identify problems before changes are promoted.

The planned testing approach may include:

- Application functionality testing.
- Automated unit or component tests, where appropriate.
- Build validation.
- Deployment verification.
- Smoke testing.
- Database connectivity testing, if applicable.
- Testing of failure and recovery scenarios.

Testing evidence and results will be documented as the implementation progresses.

## 10. Security Considerations

The project will consider security throughout the DevOps workflow, including:

- Least-privilege access.
- Avoiding shared administrative credentials.
- Keeping secrets and credentials out of the Git repository.
- Appropriate management of application configuration.
- Reviewing code changes before integration.
- Restricting access to repositories and deployment systems.
- Applying security checks appropriate to the implementation.

Credentials, passwords, API keys and other sensitive information must not be committed to this repository.

## 11. Monitoring, Logging and Recovery

The proposed solution will aim to improve operational visibility through application and system logging, monitoring and alerting.

Recovery and rollback procedures will be considered to support the restoration of service following unsuccessful deployments or application failures.

The implementation and evidence of these capabilities will be documented as they are completed.

## 12. Project Acceptance Targets

The project will be evaluated against the agreed business and technical targets.

| Target | Objective |
|---|---|
| Deployment time | Less than 20 minutes |
| Recovery/rollback time | Less than 10 minutes |
| Critical failure detection | Within 5 minutes |
| Change traceability | Releases linked to version-controlled changes, reviews, tests and approvals |
| Environment consistency | Environments created or configured using version-controlled definitions |
| Automated testing | Tests executed before promotion |
| Security | Least privilege and avoidance of shared administrative accounts |
| Sustainability | Non-production resources reduced or shut down when not required |

Actual results will be recorded and compared with these targets during evaluation.

## 13. Development Setup

Application setup instructions will be added once the application's source code, programming language and dependencies have been identified.

At present, the application source code and dependency files have not yet been added to this repository.

Once the application has been uploaded, this section will be updated with:

- Required software and prerequisites.
- Dependency installation instructions.
- Configuration requirements.
- Application startup instructions.
- Testing instructions.
- Docker build and run instructions.

## 14. Team Development Workflow

The team will use GitHub to support collaboration and traceability.

The proposed workflow is:

1. Update the local repository.
2. Create a feature branch.
3. Make changes.
4. Test changes locally.
5. Commit changes using descriptive commit messages.
6. Push the feature branch.
7. Open a pull request.
8. Obtain peer review.
9. Address review feedback.
10. Merge approved changes.

The main branch should contain reviewed and integrated work wherever practical.

## 15. Project Status

**Current status:** Development and implementation in progress.

| Component | Status |
|---|---|
| Shared GitHub repository | Established |
| Application source code | Awaiting upload |
| README documentation | In progress |
| Automated tests | Pending application integration |
| Docker | Proposed / implementation in progress |
| Jenkins CI/CD | Proposed / implementation in progress |
| Terraform | Proposed / implementation in progress |
| Ansible | Proposed / implementation in progress |
| Monitoring and recovery | Planned / implementation in progress |
| Evaluation evidence | To be collected |

Statuses will be updated as the team implements and verifies each component.

## 16. Project Evaluation

The completed solution will be evaluated against functionality, integration, automation, testing, security, reliability, business value and sustainability.

Evidence will include, where applicable:

- Git commit history.
- Pull requests and peer reviews.
- Jenkins pipeline execution.
- Automated test results.
- Docker build and deployment evidence.
- Infrastructure and configuration automation.
- Monitoring and logging evidence.
- Recovery or rollback demonstrations.
- Measured performance against acceptance targets.

The project will also identify limitations, residual risks and opportunities for future development.

---

**Module:** CMP6237 — DevOps and Enterprise Automation

**Project:** Evolving Ltd DevOps Transformation

**Assessment:** Integrated Team Project
