##### ​D10.6.2
Allocation Tag Storage

##### D10.6.2 Allocation Tag Storage

<div class="documents-inline-definition-list">

R <sub>NGLPV</sub>  
<div id="nglpv">

Storage is provided for each *Allocation Tag* associated with a *Tag Granule* of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babifjhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babifjhi">Conventional memory</a>. This is *Allocation Tag storage*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BCFRK</sub>  
<div id="bcfrk">

The result of an access to an *Allocation Tag* where *Allocation Tag storage* is not provided is <span class="small">IMPLEMENTATION DEFINED</span>.

</div>

</div>

###### D10.6.2.1 Access to Allocation Tag storage at data locations

<div class="documents-inline-definition-list">

D <sub>RQMQH</sub>  
<div id="rqmqh">

The rules in this section only apply if *Allocation Tag storage* can be accessed using a data memory effect at a separate PA.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DYBTN</sub>  
<div id="dybtn">

It is <span class="small">IMPLEMENTATION DEFINED</span> whether *Allocation Tag storage* can be accessed using a data memory effect at a separate PA.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RNGQD</sub>  
<div id="rngqd">

It is not architecturally required for an access to *Allocation Tag storage* at a *Tag location* to be coherent with an access to the same *Allocation Tag storage* at a data memory location.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JMJVY</sub>  
<div id="jmjvy">

An access to *Allocation Tag storage* at a *Tag location* can be made visible to an access to that same *Allocation Tag storage* at a data location, and vice versa, by the use of cache maintenance operations.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LMRBP</sub>  
<div id="lmrbp">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is implemented, *Allocation Tag storage* that can be accessed at a data memory location is only accessible at a data memory location in the Root PA space.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TJBLR</sub>  
<div id="tjblr">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_mec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_mec">FEAT_MEC</a> is implemented, if *Allocation Tag storage* is accessible at a data memory location, that data location is only accessible in the Root PA space, using the default MECID of zero.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VLYLK</sub>  
<div id="vlylk">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_mec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_mec">FEAT_MEC</a> is implemented, encryption of *Allocation Tags* in main memory is an optional defense in depth capability for mitigating attempts to read or corrupt tags.

</div>

</div>
