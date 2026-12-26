##### ​D4.6.8 Virtual Context Identifier
Comparators

##### D4.6.8 Virtual Context Identifier Comparators

<div class="documents-inline-definition-list">

I <sub>BXVPG</sub>  
<div id="bxvpg">

An ETE trace unit provides between zero and eight Virtual Context Identifier Comparators. Each Virtual Context Identifier Comparator can be used in any of the following ways:

- Associated with a SAC.

- Associated with an ARC.

- As an individual resource.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RTRBM</sub>  
<div id="rtrbm">

While a Virtual Context Identifier Comparator is associated with either an SAC or an ARC, only while the PE is executing with the Virtual context identifier that the Virtual Context Identifier Comparator is programmed with and when an address is accessed which the SAC or ARC is programmed to match on, the SAC or ARC signals a match.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VWYMY</sub>  
<div id="vwymy">

While a Virtual Context Identifier Comparator is used as an individual resource, when an instruction block is executed with the Virtual context identifier that matches the Virtual Context Identifier Comparator value, the Virtual Context Identifier Comparator matches.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FLXQL</sub>  
<div id="flxql">

While TRFCR_EL2.CX indicates that Virtual Context Identifier Comparators cannot match, Virtual Context Identifier Comparators do not match.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LPKBR</sub>  
<div id="lpkbr">

When the PE executes instructions in Debug state, Virtual Context Identifier Comparators do not match.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WZWLT</sub>  
<div id="wzwlt">

When the PE executes instructions in a Trace Prohibited region, Virtual Context Identifier Comparators do not match.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SCPJP</sub>  
<div id="scpjp">

When using a Virtual Context Identifier Comparator as an independent resource to activate a resource event, the time at which the resource event is activated relative to the time at which the Virtual Context Identifier Comparator becomes active might be imprecise.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LJRPW</sub>  
<div id="ljrpw">

A Virtual Context Identifier Comparator is associated with an SAC by programming TRCACATR\<n\>.CONTEXT for the SAC.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GJCRG</sub>  
<div id="gjcrg">

It might be possible for multiple matches of a Virtual context identifier to occur simultaneously. The definition of when matches occur simultaneously is <span class="small">IMPLEMENTATION SPECIFIC</span>, and might vary because of runtime conditions. However, an example of when multiple matches might occur simultaneously is when multiple instructions are observed in the same processor clock cycle, so that multiple comparisons take place.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JNNDL</sub>  
<div id="jnndl">

When multiple Virtual Context Identifier Comparator matches occur simultaneously for one Virtual Context Identifier Comparator, both of the following are true:

- The Virtual Context Identifier Comparator signals a match at least once.

- The Virtual Context Identifier Comparator does not signal more matches than the number of instructions that are executed with the Virtual context identifier that the Virtual Context Identifier Comparator is programmed with.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NPPCF</sub>  
<div id="nppcf">

A Virtual Context Identifier Comparator might signal a match on Speculative execution, that is, a Virtual Context Identifier Comparator might signal a match when the PE speculatively changes the Virtual context identifier.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PPWXT</sub>  
<div id="ppwxt">

The Virtual context identifier might change at points which are not Context synchronization events, for example when a System instruction is used to write to CONTEXTIDR_EL2. In these scenarios, the Virtual Context Identifier Comparator might compare against the old or new Virtual context identifier value for any instruction after the *P0 element* before the System instruction, up to the Context synchronization event after the System instruction.

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4b0?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4b0" />

</div>

</div>

</div>

</div>
