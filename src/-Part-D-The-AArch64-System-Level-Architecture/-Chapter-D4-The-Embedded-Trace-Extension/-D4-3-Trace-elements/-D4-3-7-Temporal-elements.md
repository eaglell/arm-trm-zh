##### ​D4.3.7 Temporal elements

##### D4.3.7 Temporal elements

<div class="documents-inline-definition-list">

I <sub>HHXND</sub>  
<div id="hhxnd">

Temporal elements provide information about the passage of time within the trace element stream. The following temporal elements are supported by ETE:

The Cycle Count element  
Indicates the passage of PE clock cycles within the trace element stream.

The Timestamp element  
Indicates the passage of time within the trace element stream.

The Timestamp Marker element  
Indicates that the most recent *P0 element*, *Event element*, *Instrumentation element* has been timestamped and that a subsequent *Timestamp element* contains the timestamp value.

</div>

</div>

###### D4.3.7.1 Cycle Count element

<div class="documents-inline-definition-list">

I <sub>NVGJP</sub>  
<div id="nvgjp">

Each *Cycle Count element* is associated with a *Commit element*, and when a *Commit element* is generated, a *Cycle Count element* might also be generated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BZQWX</sub>  
<div id="bzqwx">

Each *Cycle Count element* is associated with the most recent *Commit element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VZXNN</sub>  
<div id="vzxnn">

A *Cycle Count element* indicates the number of PE clock cycles between the two most recent *Commit elements* that both have an associated *Cycle Count element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FHGKM</sub>  
<div id="fhgkm">

Not every *Commit element* is required to have an associated *Cycle Count element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VNYMN</sub>  
<div id="vnymn">

*Cycle Count elements* are generated in order relative to *Commit elements*.

</div>

</div>

###### D4.3.7.2 Timestamp element

<div class="documents-inline-definition-list">

I <sub>LKDJM</sub>  
<div id="lkdjm">

The *Timestamp element* inserts a global timestamp value into the trace element stream.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BLBJX</sub>  
<div id="blbjx">

The source for timestamp reported in the timestamp element is controlled by:

- TRFCR_EL1.TS.

- TRFCR_EL2.TS.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BRJJF</sub>  
<div id="brjjf">

A timestamp value of zero indicates that the timestamp value is <span class="small">UNKNOWN</span>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VTLTF</sub>  
<div id="vtltf">

An <span class="small">UNKNOWN</span> timestamp value might occur if the system does not support timestamping or if the timestamp is temporarily unavailable.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YQJDR</sub>  
<div id="yqjdr">

The source for the payload of *Timestamp elements* is controlled by the TRFCR registers and the virtual timers. It is expected that these registers will be changed by context switch software. As a result it is possible that payloads of *Timestamp elements* might appear to have discontinuities, and even go backwards, if the source of the timestamp changes, or any context switching changes the System registers which control the timestamp value.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MCSGX</sub>  
<div id="mcsgx">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-2-The-Armv9-1-architecture-extension?lang=en#feat_feat_etev1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-2-The-Armv9-1-architecture-extension?lang=en#feat_feat_etev1p1">FEAT_ETEv1p1</a> is implemented, then when there has been a *Timestamp Marker element* before the *Timestamp element*, the *Timestamp element* contains the timestamp value of the most recent of the following before the *Timestamp Marker element*:

- P0 element.

- Event element.

- Instrumentation element.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DGTJZ</sub>  
<div id="dgtjz">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-2-The-Armv9-1-architecture-extension?lang=en#feat_feat_etev1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-2-The-Armv9-1-architecture-extension?lang=en#feat_feat_etev1p1">FEAT_ETEv1p1</a> is not implemented or if there has not been a *Timestamp Marker element* before the *Timestamp element*, the *Timestamp element* contains the timestamp value of the most recent of the following before the *Timestamp element*:

- P0 element.

- Event element.

- Instrumentation element.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PXZVX</sub>  
<div id="pxzvx">

If TRCIDR0.TSMARK is 1 and there is no previous *Timestamp Marker element*, the *Timestamp element* is for a *P0 element*, *Event element*, or *Instrumentation element* which is before the start of the trace. This scenario might occur when trace analysis starts at a *Trace Info element* which is not the first *Trace Info element*, and the *Timestamp Marker element* was generated before the *Trace Info element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CSZYW</sub>  
<div id="cszyw">

The requirement for a *Timestamp Marker element* for every *Timestamp element* is to avoid needing to indicate if there has been a *Timestamp Marker element* at a Trace Info point. This allows a trace analyzer to assume there is a *Timestamp Marker element* (or not) before the Trace Info, based on a static piece of information.

</div>

</div>

###### D4.3.7.3 Timestamp Marker element

<div class="documents-inline-definition-list">

R <sub>RFYPT</sub>  
<div id="rfypt">

The *Timestamp Marker element* indicates the most recent *P0 element*, *Event element*, or *Instrumentation element* has been timestamped, and that a *Timestamp element* will follow containing the timestamp value.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SZRHP</sub>  
<div id="szrhp">

*Timestamp Marker element*s are generated in order with respect to *P0 element*s, *Event element*s, and *Instrumentation element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DCRVK</sub>  
<div id="dcrvk">

*Timestamp Marker element*s are not canceled by *Cancel elements*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DLCLX</sub>  
<div id="dlclx">

A *Cancel element* might cause a *P0 element* to be canceled and if there is a *Timestamp Marker element* that is associated with that *P0 element* then the *Timestamp Marker element* is not associated with any *P0 element*. The *Timestamp element* which is associated with the *Timestamp Marker element* is unaffected, and is still usable for timestamping the approximate position in the trace stream.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VWJVC</sub>  
<div id="vwjvc">

If 2 *Timestamp Marker element*s occur without a *Timestamp element* between them, the oldest *Timestamp Marker element* is ignored.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JNWJY</sub>  
<div id="jnwjy">

If an *Overflow element* or *Discard element* occurs after a *Timestamp Marker element* and before a *Timestamp element*, the *Timestamp Marker element* is ignored.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LWZXK</sub>  
<div id="lwzxk">

If *Timestamp Marker element*s are generated by the trace unit, every *Timestamp element* must have a corresponding *Timestamp Marker element* generated before the *Timestamp element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JGKZJ</sub>  
<div id="jgkzj">

The generation of *Timestamp Marker element*s is indicated in TRCIDR0.TSMARK.

</div>

</div>
