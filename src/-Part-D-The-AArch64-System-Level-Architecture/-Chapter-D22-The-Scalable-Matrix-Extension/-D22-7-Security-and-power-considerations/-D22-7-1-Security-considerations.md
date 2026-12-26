##### ​D22.7.1
Security considerations

##### D22.7.1 Security considerations

<div class="documents-inline-definition-list">

I <sub>DXRGG</sub>  
<div id="dxrgg">

All SME load and store instructions adhere to the memory access permissions model in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture?lang=en#caciiijc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture?lang=en#caciiijc">The AArch64 Virtual Memory System Architecture</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MGLWR</sub>  
<div id="mglwr">

SME architectural state can be access-controlled, meaning that higher levels of privilege can trap access to the state from the same or lower levels of privilege.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CYPJJ</sub>  
<div id="cypjj">

System software has controls available to save and restore state between unrelated pieces of software, and must ensure that steps are taken to preserve isolation and privacy.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TDPHC</sub>  
<div id="tdphc">

Operations performed in *Streaming SVE mode* respect the requirements of PSTATE.DIT. <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_dit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_dit">FEAT_DIT</a> requires data-independent timing when enabled.

</div>

</div>
