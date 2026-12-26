##### ​D4.6.7 Context Identifier
Comparator

##### D4.6.7 Context Identifier Comparator

<div class="documents-inline-definition-list">

I <sub>KDSNY</sub>  
<div id="kdsny">

An ETE trace unit provides between zero and eight Context Identifier Comparators. Each Context Identifier Comparator can be used in any of the following ways:

- Associated with a SAC.

- Associated with an ARC.

- As an individual resource.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DCCBY</sub>  
<div id="dccby">

While a Context Identifier Comparator is associated with either an SAC or an ARC, only while the PE is executing with the Context identifier that the Context Identifier Comparator is programmed with and when an address is accessed which the SAC or ARC is programmed to match on, the SAC or ARC signals a match.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BKQKQ</sub>  
<div id="bkqkq">

While a Context Identifier Comparator is used as an individual resource, when an instruction block is executed with the Context identifier that the Context Identifier Comparator is programmed with, the Context Identifier Comparator matches.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PBXRH</sub>  
<div id="pbxrh">

When using a Context Identifier Comparator as an independent resource to activate a resource event, the time that the resource event is activated relative to the time that the Context Identifier Comparator becomes active might be imprecise.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RBLYL</sub>  
<div id="rblyl">

It might be possible for multiple matches of a Context Identifier Comparator to occur simultaneously. The definition of when matches occur simultaneously is <span class="small">IMPLEMENTATION SPECIFIC</span>, and might vary because of runtime conditions. However, an example of when multiple matches might occur simultaneously is when multiple instructions are observed in the same processor clock cycle, so that multiple comparisons take place.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MPJBW</sub>  
<div id="mpjbw">

When multiple Context Identifier Comparator matches occur simultaneously for one Context Identifier Comparator, all of the following are true:

- The Context Identifier Comparator signals a match at least once.

- The Context Identifier Comparator does not signal more matches than the number of instructions that are executed with the Context identifier that the Context Identifier Comparator is programmed with.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HDCJK</sub>  
<div id="hdcjk">

A Context Identifier Comparator might match on Speculative execution, that is, a Context Identifier Comparator might match if the PE speculatively changes the Context identifier.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MCYYC</sub>  
<div id="mcyyc">

When the PE executes instructions in Debug state, Context Identifier Comparators do not match.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SRZGJ</sub>  
<div id="srzgj">

When the PE executes instructions in a Trace Prohibited region, Context Identifier Comparators do not match.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GKDRL</sub>  
<div id="gkdrl">

The Context identifier might change at points that are not Context synchronization events, for example when a System instruction is used to write to the current Context identifier register. In these scenarios, the Context Identifier Comparator might compare against the old or new Context identifier value for any instruction after the *P0 element* before the System instruction, up to the Context synchronization event after the System instruction.

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b063?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b063" />

</div>

</div>

</div>

</div>
