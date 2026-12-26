##### ​D4.6.5
Resource organization

##### D4.6.5 Resource organization

<div class="documents-inline-definition-list">

I <sub>NJLRF</sub>  
<div id="njlrf">

There are 2 types of resources:

- Precise resources.

- Imprecise resources.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JCKLL</sub>  
<div id="jckll">

Each resource has a current state, which is output as a *Resource state*. The Resource state is selected by Resource Selectors, and then used by various trace unit functions as a *Resource event*, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-5-Resource-organization?lang=en#fig_mdfig_resource_org" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-5-Resource-organization?lang=en#fig_mdfig_resource_org">Figure D4-17</a>.

<div id="fig_mdfig_resource_org" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-17 Resources organization</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a193?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a193" alt="Resources organization" />

</div>

</div>

</div>

###### D4.6.5.1 Precise resources

<div class="documents-inline-definition-list">

I <sub>QSPKY</sub>  
<div id="qspky">

The precise resources are used in the evaluation of the ViewInst include/exclude function and the ViewInst start/stop function.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WNGDH</sub>  
<div id="wngdh">

The trace unit evaluates the precise resources for each instruction block. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-7-Visibility-of-the-PE-operation?lang=en#mdsec_instuction_block" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-7-Visibility-of-the-PE-operation?lang=en#mdsec_instuction_block">Instruction block</a> for more details.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NFDCZ</sub>  
<div id="nfdcz">

The trace unit maintains execution order of the precise resources.

<div id="fig_mdfig_precise_resource_path" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-18 Precise resource path</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8acfd?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8acfd" alt="Precise resource path" />

</div>

</div>

</div>

###### D4.6.5.2 Imprecise resources

<div class="documents-inline-definition-list">

I <sub>NNHSY</sub>  
<div id="nnhsy">

If a Resource is not a precise resource, it is an imprecise resource.

<div id="fig_mdfig_imprecise_resrouce_path" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-19 Imprecise resource path</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a502?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a502" alt="Imprecise resource path" />

</div>

</div>

</div>

###### D4.6.5.3 Selecting a resource or a pair of resources

<div class="documents-inline-definition-list">

I <sub>BRQFW</sub>  
<div id="brqfw">

A resource is selected by using a Resource Selector.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QDJVV</sub>  
<div id="qdjvv">

Each Resource Selector uses one of the 30 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;n&gt;</a> registers. The trace unit implements Resource Selectors in pairs, so that a maximum of 15 programmable pairs can be implemented.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NRSGN</sub>  
<div id="nrsgn">

Resource Selector 0 always provides a FALSE result.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SXSQT</sub>  
<div id="sxsqt">

While the resources are in the Running state, Resource Selector 1 provides a TRUE result.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TQVKS</sub>  
<div id="tqvks">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-39-TRCIDR4--Trace-ID-Register-4?lang=en#reg_aarch64_trcidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-39-TRCIDR4--Trace-ID-Register-4?lang=en#reg_aarch64_trcidr4">TRCIDR4</a>.NUMRSPAIR indicates how many pairs of Resource Selectors are implemented.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MSHWC</sub>  
<div id="mshwc">

Resource Selectors can be used in pairs or used individually. When a pair of Resource Selectors is used, a Boolean function can be applied to the outputs of the combination of selected resources. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-5-Resource-organization?lang=en#fig_mdfig_resource_selector_pair" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-5-Resource-organization?lang=en#fig_mdfig_resource_selector_pair">Figure D4-21</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WZVDQ</sub>  
<div id="wzvdq">

While <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;n&gt;</a>.SELECT\[m\] is 1, the Resource Selector selects the Resource Number m of the group selected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;n&gt;</a>.GROUP as described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-5-Resource-organization?lang=en#tbl_mdtbl_resource_grouping" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-5-Resource-organization?lang=en#tbl_mdtbl_resource_grouping">Table D4-26</a>.

<div>

| Group    | Resource Number | Resource                                  |
|----------|-----------------|-------------------------------------------|
| `0b0000` | 0-3             | External Input Selectors 0-3              |
|          | 4-15            | Reserved                                  |
| `0b0001` | 0-7             | PE Comparator Inputs 0-7                  |
|          | 8-15            | Reserved                                  |
| `0b0010` | 0               | Counter 0 at zero                         |
|          | 1               | Counter 1 at zero                         |
|          | 2               | Counter 2 at zero                         |
|          | 3               | Counter 3 at zero                         |
|          | 4               | Sequencer state 0                         |
|          | 5               | Sequencer state 1                         |
|          | 6               | Sequencer state 2                         |
|          | 7               | Sequencer state 3                         |
|          | 8-15            | Reserved                                  |
| `0b0011` | 0-7             | Single-shot Comparator Control 0-7        |
|          | 8-15            | Reserved                                  |
| `0b0100` | 0-15            | Single Address Comparator 0-15            |
| `0b0101` | 0-7             | Address Range Comparator 0-7              |
|          | 8-15            | Reserved                                  |
| `0b0110` | 0-7             | Context Identifier Comparator 0-7         |
|          | 8-15            | Reserved                                  |
| `0b0111` | 0-7             | Virtual Context Identifier Comparator 0-7 |
|          | 8-15            | Reserved                                  |
| `0b1xxx` | 0-15            | Reserved                                  |

Table D4-26 Resource grouping

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HVNQG</sub>  
<div id="hvnqg">

While <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;n&gt;</a>.INV is set to 0 and one or more resources in a group are selected, when any of the outputs of the selected resources are high, the Resource Selector fires.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WFGMY</sub>  
<div id="wfgmy">

While <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;n&gt;</a>.INV is set to 1, when none of the outputs of the selected resources are high, the Resource Selector fires.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SZZMP</sub>  
<div id="szzmp">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-5-Resource-organization?lang=en#fig_mdfig_resource_selector" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-5-Resource-organization?lang=en#fig_mdfig_resource_selector">Figure D4-20</a> summarizes the process of resource selection.

<div id="fig_mdfig_resource_selector" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-20 A Resource Selector</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae84?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae84" alt="A Resource Selector" />

</div>

</div>

</div>

###### D4.6.5.4 A Resource Selector pair

<div class="documents-inline-definition-list">

I <sub>DLRMJ</sub>  
<div id="dlrmj">

The Resource Selectors are arranged in pairs, and the result of each of a pair of Resource Selectors can be combined using a Boolean function and used to drive other resources and events in the trace unit.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KTNJM</sub>  
<div id="ktnjm">

For each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;n&gt;</a> register which is the lower register for a pair of Resource Selectors, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;n&gt;</a> register has the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;n&gt;</a>.PAIRINV field.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QKTSJ</sub>  
<div id="qktsj">

For example:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR2</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR3</a> constitute a Resource Selector pair. In this case:

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR2</a> is the lower register.

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR2</a>.PAIRINV optionally inverts the result of the Boolean function that is applied to the outputs of the combination of selected resources.

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR3</a> is the upper register.

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR3</a>.PAIRINV is <span class="small">RES0</span>.

This means that, when a Resource Selector pair is used, the following scenario is possible:

- One <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;n&gt;</a> might select only one resource within the group.

- The other <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-53-TRCRSCTLR-n---Trace-Resource-Selection-Control-Register--n---n---2---31?lang=en#reg_aarch64_trcrsctlrn">TRCRSCTLR&lt;n&gt;</a> might select more than one resource from the group, so that the result is a logical OR of the selected resources.

- A Boolean function, for example a logical AND, might be applied to the outputs of the combination of selected resources.

- The result of that Boolean function might be inverted by using PAIRINV.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LPJXK</sub>  
<div id="lpjxk">

In <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-5-Resource-organization?lang=en#fig_mdfig_resource_selector_pair" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-5-Resource-organization?lang=en#fig_mdfig_resource_selector_pair">Figure D4-21</a>, the Boolean function is selected by using the INV field for each Resource Selector, with the PAIRINV field for each Resource Selector pair, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-5-Resource-organization?lang=en#tbl_mdtbl_selecting_a_boolean_function" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-5-Resource-organization?lang=en#tbl_mdtbl_selecting_a_boolean_function">Table D4-27</a>.

<div id="fig_mdfig_resource_selector_pair" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-21 A Resource Selector pair</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad77?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad77" alt="A Resource Selector pair" />

</div>

<div>

| Function          | PAIRINV | Resource A INV | Resource B INV |
|-------------------|---------|----------------|----------------|
| A AND B           | `0b0`   | `0b0`          | `0b0`          |
| NOT(A AND B)      | `0b1`   | `0b0`          | `0b0`          |
| Reserved          | `0b0`   | `0b0`          | `0b1`          |
| NOT(A) OR B       | `0b1`   | `0b0`          | `0b1`          |
| NOT(A) AND B      | `0b0`   | `0b1`          | `0b0`          |
| Reserved          | `0b1`   | `0b1`          | `0b0`          |
| NOT(A) AND NOT(B) | `0b0`   | `0b1`          | `0b1`          |
| A OR B            | `0b1`   | `0b1`          | `0b1`          |

Table D4-27 Selecting a Boolean function

</div>

</div>

</div>
