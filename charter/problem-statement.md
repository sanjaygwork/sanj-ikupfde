
# Systems

1. claims management system
2. policy administration system
3. document storage


Problem statement:
All steps of claim processing are manual. Need to automate some / multiple steps so that adjuster time on each claim is minimized and adjustor can focus on evaluating the claim rather than collecting information from various manual sources.
reduce the time to process each claim, reduce time to move claim to various statuses
notification to claimer as certain steps are completed


# Proposed system Scope:

1. validate the claim against known data like customer data, policy data, 
1. validate the claim against - policy inclusion clauses,  policy exclusion clauses
1. policy fraud PDF injection detection


# Assumptions
1. number if issues per claim - limit to 1 (e.g. if 2 minor accidents / fenderbenders in one day, these have to he different claims)
2. policy numbers do not have chars that are not valid part of file name e.g. colon
2. source / PRD data is ready to be pulled
2. servers are acquired / provisioned or have approval to use cloud providers
2. any delays in access to data, server setup or readiness will delay subsequent deliverables




# out-of-scope

1. UI to capture claim
2. reports
3. integration with accounting/banking system



# Open questions

1. what is the volume of claims per day, per week etc.
2. how many adjusters do you have? (trying to guage cases/adjustor/day)
any peak periods e.g. Thanksgiving to New year - 


# input output Systems
 
## 1. claims management system
1. initial claim submission data holder
1. claim status - new, review, outcome (), closed (=completed)
1. claim process definition - lists each step and system acting for this step
1. once submitted, claim description, vehicle, incident date cannot be modified by submitter. 
1. separate notes section to allow claimer to submit additional notes, editable. All changes tracked.
1. claimer has the option to withdraw claim anytime before it is in  fully-processed status
adjuster can mark claim as denied, with reason to deny in text along with system findings e.g. windshield is not covered in policy
1. adjustor / system can add tasks, impacted sub-items etc.



## 2. policy administration system
1. create policy - data - coverage amt, start date, end date, customer address, 
1. item details e.g. vehicle make, model, year, current value, acquisition date


## 3. document storage

1. PDF once created cannot be edited / modified.
2. process the document on insert e.g. any parsing, metadata extraction
3. document status starts with New, parsing (metadata parsing, security check etc. ongoing / or queued up), ready (=ready for retrieval, view by adjustor etc)
4. filename must have policy number
5. max file size is 5MB



# intellectual property and data handling terms

1. intellectual property ownership will be with Sanjay (transfer for a additional fee, as is)
1. data to be owned by customer
1. any test data created during the project will be given to customer


# timeline


## Week 1
1. detailed requirements docs
1. detailed system design docs, data flow doc


## Week 2
1. build claim processing
1. build adjustor review UI, process adjustor actions (approve, reject, need more info from claimer)

## Week 3
continue claim processing
unit test components
begin end-to-end flow test

## Week 4
continue end-to-end flow test
prepare system sizing / setup documents


## Week 5

UAT, UAT sign off, prep prod envt, deploy to prd, smoke test

