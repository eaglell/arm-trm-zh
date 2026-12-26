##### ​B1.4.8 ZA storage

##### B1.4.8 ZA storage

<div class="documents-inline-definition-list">

R <sub>FFWLL</sub>  
<div id="ffwll">

A PE with <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a> has *ZA storage*.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>JBVYJ</sub>  
<div id="jbvyj">

There are the following terms for the number of elements in a vector of SVL bits:

SVL <sub>B</sub>  
The number of byte elements, SVL ÷ 8.

SVL <sub>H</sub>  
The number of halfword elements, SVL ÷ 16.

SVL <sub>S</sub>  
The number of word elements, SVL ÷ 32.

SVL <sub>D</sub>  
The number of doubleword elements, SVL ÷ 64.

SVL <sub>Q</sub>  
The number of quadword elements, SVL ÷ 128.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SSXPL</sub>  
<div id="ssxpl">

ZA storage is architectural register state consisting of a two-dimensional ZA array of \[SVL<sub>B</sub> × SVL<sub>B</sub>\] bytes.

</div>

</div>

See also:

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-7-About-PSTATE-ZA?lang=en#beihfiejg9" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-7-About-PSTATE-ZA?lang=en#beihfiejg9">About PSTATE.ZA</a>.

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE/-B1-3-1-Accessing-PSTATE-fields-at-EL0?lang=en#beibigdgb2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-3-Process-state--PSTATE/-B1-3-1-Accessing-PSTATE-fields-at-EL0?lang=en#beibigdgb2">Accessing PSTATE fields at EL0</a>.

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-6-Streaming-SVE-mode?lang=en#beigieigd1">Streaming SVE mode</a>.
