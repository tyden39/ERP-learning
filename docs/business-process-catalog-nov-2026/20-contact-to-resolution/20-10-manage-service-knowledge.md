# Manage service knowledge (20.10.000.000)

End-to-end process: **Contact to resolution** (20.00.000.000). Source: Microsoft Dynamics 365 Business Process Catalog, Nov 2026.
Hierarchy: Process area (#) > Process (##) > Scenario (###) > System process (####) > Test cases (list).

- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Customer Service; Microsoft Copilot Studio
- APQC: 6.2 Plan and manage customer service contacts
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/overview-knowledge-management

Service knowledge management maintains the guidance people and automated assistance use to answer questions and resolve issues. It includes identifying knowledge gaps, creating reusable articles, maintaining their accuracy and retiring guidance that is no longer suitable. Knowledge owners coordinate subject expertise and review responsibility so that content can be used by its intended audience. This capability manages the knowledge lifecycle rather than the handling of an individual service request.


## Create knowledge base articles (20.10.010.000)

- Work item type: Process
- Type: Master data
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Copilot Cowork; Customer Service
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/create-templates-knowledge-article
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/customer-service-hub-user-guide-knowledge-article
https://learn.microsoft.com/en-us/power-platform/admin/create-templates-articles

Knowledge authors turn established service information and resolution experience into reusable articles. They identify the question being answered, the intended audience and the guidance that needs to be communicated. Content is prepared for the organization's review and publication practices rather than assumed to be approved merely because a draft exists. The outcome is a knowledge asset that can support later assistance and reduce repeated investigation.

### Convert a case to a knowledge article in Dynamics 365 Customer Service (20.10.010.010)

- Work item type: Scenario
- Type: Transactional
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/create-templates-knowledge-article
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/customer-service-hub-user-guide-convert-case-to-knowledge-article
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/customer-service-hub-user-guide-knowledge-article

In Dynamics 365 Customer Service, knowledge authors reuse the established findings of a service case as the basis for an article. The guidance is separated from customer-specific details and prepared for editorial review. The outcome is a knowledge asset that can support later assistance and reduce repeated investigation.

### Create knowledge base articles in Dynamics 365 Customer Service (20.10.010.100)

- Work item type: Scenario
- Type: Master data
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/create-templates-knowledge-article
https://learn.microsoft.com/en-us/dynamics365/customer-service/use/customer-service-hub-user-guide-knowledge-article
https://learn.microsoft.com/en-us/power-platform/admin/create-templates-articles

In Dynamics 365 Customer Service, knowledge authors prepare an article that explains a reusable answer or resolution approach. They identify the intended readers and organize guidance so that it can be reviewed and used beyond the originating request. The outcome is a knowledge asset that can support later assistance and reduce repeated investigation.

#### Configure knowledge article categories (20.10.010.100.030)

- Work item type: System process
- Type: Setup
- Status: 60 - Deprecated
- Products: Contact Center
- Menu path: Support experience > Knowledge > Categories
- Menu item: &pagetype=entitylist&etn=category&viewid=d9f3c7f5-7e80-4dce-b889-4d46e9ce9931&viewType=1039
- Alt. sequence: 20.20.040.060.010
- Functional area: Functional areas > Customer experience > Contact center > Customer service

Configure and maintain Support experience > Knowledge > Categories for the parent scenario.

#### Configure knowledge creation settings (20.10.010.100.040)

- Work item type: System process
- Type: Setup
- Status: 60 - Deprecated
- Products: Contact Center
- Menu path: Support experience > Knowledge > Knowledge creation
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.KnowledgeSettingControl&data=%7B"settingType"%3A"knowledgecreationfromknowledge"%7D
- Alt. sequence: 20.20.040.060.020
- Functional area: Functional areas > Customer experience > Contact center > Customer service

Configure and maintain Support experience > Knowledge > Knowledge creation for the parent scenario.

### Create knowledge base articles in Dynamics 365 Supply Chain Management (20.10.010.200)

- Work item type: Scenario
- Type: Master data
- Status: 30 - Updated
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Supply Chain Management, knowledge authors prepare an article that explains a reusable answer or resolution approach. They identify the intended readers and organize guidance so that it can be reviewed and used beyond the originating request. The outcome is a knowledge asset that can support later assistance and reduce repeated investigation.

### Import knowledge base articles into Dynamics 365 Customer Service (20.10.010.300)

- Work item type: Scenario
- Type: Master data
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, knowledge owners bring existing article content into the application's knowledge collection. They consider relevance, duplication and content ownership before treating imported material as maintained guidance. The outcome is a knowledge asset that can support later assistance and reduce repeated investigation.

### Import knowledge base articles in Dynamics 365 Supply Chain Management (20.10.010.400)

- Work item type: Scenario
- Type: Master data
- Status: 30 - Updated
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Supply Chain Management, knowledge owners bring existing article content into the application's knowledge collection. They consider relevance, duplication and content ownership before treating imported material as maintained guidance. The outcome is a knowledge asset that can support later assistance and reduce repeated investigation.

### Create knowledge articles from resolved cases using Customer Knowledge Management Agent in Dynamics 365 Customer Service (20.10.010.500)

- Work item type: Scenario
- Type: Master data
- Status: 10 - New
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/dynamics365/customer-service/administer/admin-km-agent

Knowledge managers use the Customer Knowledge Management Agent in Dynamics 365 Customer Service to generate draft knowledge articles from resolved cases, conversations, emails, and notes, both as cases close and in bulk from case history. Drafts go through review before publishing, so that the knowledge base captures proven solutions for future cases.

### Harvest knowledge from resolved cases with Service for Cowork (20.10.010.600)

- Work item type: Scenario
- Type: Master data
- Status: 10 - New
- Products: Copilot Cowork
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/microsoft-365/copilot/cowork/cowork-available-plugins

Representatives use Copilot Cowork with the Service for Cowork plugin to turn a confirmed resolution or workaround from a resolved case into draft knowledge guidance. Knowledge owners review the draft before publishing, so proven fixes become reusable for future cases.

## Identify knowledge needs (20.10.020.000)

- Work item type: Process
- Type: Master data
- Status: 30 - Updated
- Products: Customer Service
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Service and knowledge teams identify subjects for which existing guidance does not adequately meet demand. They examine recurring questions, unresolved issues and gaps observed during service work. Findings are considered for usefulness and priority before an article is commissioned. The outcome is an understood knowledge need, not an unreviewed assumption about the correct solution.

### Configure knowledge search and self-service in Dynamics 365 Contact Center (20.10.020.010)

- Work item type: Scenario
- Type: Setup
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.20.040.030
- Functional area: Functional areas > Customer experience > Contact center > Customer service

Define how support representatives and customers discover and access knowledge in Dynamics 365 Contact Center. This scenario covers external and integrated knowledge providers, search filters and parameters, eligible knowledge record types, and the customer knowledge portal as one coherent knowledge discovery and self-service capability.

#### Configure external knowledge search parameters (20.10.020.010.010)

- Work item type: System process
- Type: Setup
- Status: 60 - Deprecated
- Products: Contact Center
- Menu path: Support experience > Knowledge > External search parameters
- Menu item: &pagetype=entitylist&etn=msdyn_kmfederatedsearchconfig&viewid=6533a954-aae4-4a15-be2e-5bfe28d7b646&viewType=1039
- Alt. sequence: 20.20.040.030.010
- Functional area: Functional areas > Customer experience > Contact center > Customer service

Configure and maintain Support experience > Knowledge > External search parameters for the parent scenario.

#### Configure knowledge search filters (20.10.020.010.020)

- Work item type: System process
- Type: Setup
- Status: 60 - Deprecated
- Products: Contact Center
- Menu path: Support experience > Knowledge > Filters
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.KnowledgeSettingControl&data=%7B"settingType"%3A"filters"%7D
- Alt. sequence: 20.20.040.030.020
- Functional area: Functional areas > Customer experience > Contact center > Customer service

Configure and maintain Support experience > Knowledge > Filters for the parent scenario.

#### Configure integrated knowledge search providers (20.10.020.010.030)

- Work item type: System process
- Type: Setup
- Status: 60 - Deprecated
- Products: Contact Center
- Menu path: Support experience > Knowledge > Integration search providers
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.KnowledgeSettingControl&data=%7B"settingType"%3A"unifiedsearch"%7D
- Alt. sequence: 20.20.040.030.030
- Functional area: Functional areas > Customer experience > Contact center > Customer service

Configure and maintain Support experience > Knowledge > Integration search providers for the parent scenario.

#### Configure the customer knowledge portal (20.10.020.010.040)

- Work item type: System process
- Type: Setup
- Status: 60 - Deprecated
- Products: Contact Center
- Menu path: Support experience > Knowledge > Portal
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.KnowledgeSettingControl&data=%7B"settingType"%3A"portals"%7D
- Alt. sequence: 20.20.040.030.040
- Functional area: Functional areas > Customer experience > Contact center > Customer service

Configure and maintain Support experience > Knowledge > Portal for the parent scenario.

#### Configure knowledge record types (20.10.020.010.050)

- Work item type: System process
- Type: Setup
- Status: 60 - Deprecated
- Products: Contact Center
- Menu path: Support experience > Knowledge > Record types
- Menu item: &pagetype=control&controlName=MscrmControls.ModernAdmin.KnowledgeSettingControl&data=%7B"settingType"%3A"recordtypes"%7D
- Alt. sequence: 20.20.040.030.050
- Functional area: Functional areas > Customer experience > Contact center > Customer service

Configure and maintain Support experience > Knowledge > Record types for the parent scenario.

### Identify and document common product issues in Dynamics 365 Customer Service (20.10.020.100)

- Work item type: Scenario
- Type: Master data
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Customer Service, knowledge owners examine recurring product questions and document gaps in available guidance. The result identifies a need for content rather than assuming the investigation has already established the correct answer. The outcome is an understood knowledge need, not an unreviewed assumption about the correct solution.

### Establish standard operating procedures in Dynamics 365 Customer Service (20.10.020.200)

- Work item type: Scenario
- Type: Master data
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.10.020.100
- Functional area: Functional areas > Customer experience > Contact center > Customer service

### Establish troubleshooting guides in Dynamics 365 Customer Service (20.10.020.300)

- Work item type: Scenario
- Type: Master data
- Status: 60 - Deprecated
- Products: Customer Service
- Alt. sequence: 20.10.020.100
- Functional area: Functional areas > Customer experience > Contact center > Customer service

## Maintain knowledge base articles (20.10.030.000)

- Work item type: Process
- Type: Master data
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management; Microsoft Copilot Studio
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/review-ka

Knowledge owners keep existing articles accurate, relevant and suitable for their intended readers. They consider changes in products, policies and service experience when deciding which content needs revision. Updates preserve a clear distinction between draft changes and approved guidance. The outcome is maintained knowledge that service teams can assess and reuse with confidence in its currency.

### Update knowledge base articles in Dynamics 365 Customer Service (20.10.030.100)

- Work item type: Scenario
- Type: Master data
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/review-ka

In Dynamics 365 Customer Service, knowledge owners revise an existing article when guidance needs correction or improvement. They distinguish draft changes from the content approved for the article's intended audience. The outcome is maintained knowledge that service teams can assess and reuse with confidence in its currency.

### Update knowledge base articles in Dynamics 365 Supply Chain Management (20.10.030.200)

- Work item type: Scenario
- Type: Master data
- Status: 30 - Updated
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Supply Chain Management, knowledge owners revise an existing article when guidance needs correction or improvement. They distinguish draft changes from the content approved for the article's intended audience. The outcome is maintained knowledge that service teams can assess and reuse with confidence in its currency.

### Maintain knowledge article metadata with a Copilot Studio agent (20.10.030.300)

- Work item type: Scenario
- Type: Master data
- Status: 10 - New
- Products: Microsoft Copilot Studio
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://adoption.microsoft.com/scenario-library/customer-service/
https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio

Knowledge teams build an agent in Copilot Studio that classifies knowledge articles, applies metadata tags, and tracks article versions. Consistent, current metadata keeps articles easy to find and helps article owners see which content needs an update.

## Retire knowledge base articles (20.10.040.000)

- Work item type: Process
- Type: Master data
- Status: 30 - Updated
- Products: Business Central; Field Service; Finance; Supply Chain Management
- APQC: 6.2.2 Manage customer service problems, requests, and inquiries
- Functional area: Business process catalog > Contact to resolution
- References: https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/case-to-resolution-introduction

Knowledge owners withdraw guidance that is obsolete, incorrect or no longer appropriate for continued use. They consider the reason for retirement, any replacement content and the need to retain historical context. Retirement is distinguished from revising an article or deleting its history. The outcome reduces reliance on unsuitable guidance while preserving the organization's knowledge-management responsibilities.

### Retire knowledge base articles in Dynamics 365 Customer Service (20.10.040.100)

- Work item type: Scenario
- Type: Master data
- Status: 30 - Updated
- Products: Customer Service
- Functional area: Functional areas > Customer experience > Contact center > Customer service
- References: https://learn.microsoft.com/en-us/dynamics365/customer-service/use/customer-service-hub-user-guide-convert-case-to-knowledge-article

In Dynamics 365 Customer Service, knowledge owners withdraw an article that is no longer suitable for continued use. They consider replacement guidance and the need to preserve historical context without treating retirement as deletion. The outcome reduces reliance on unsuitable guidance while preserving the organization's knowledge-management responsibilities.

### Retire knowledge base articles in Dynamics 365 Supply Chain Management (20.10.040.200)

- Work item type: Scenario
- Type: Master data
- Status: 30 - Updated
- Products: Supply Chain Management
- Functional area: Functional areas > Customer experience > Contact center > Customer service

In Dynamics 365 Supply Chain Management, knowledge owners withdraw an article that is no longer suitable for continued use. They consider replacement guidance and the need to preserve historical context without treating retirement as deletion. The outcome reduces reliance on unsuitable guidance while preserving the organization's knowledge-management responsibilities.
