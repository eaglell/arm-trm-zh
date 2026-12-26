#### ​D8.9
Logical Address Tagging

#### D8.9 Logical Address Tagging

<div class="documents-inline-definition-list">

R <sub>MWZSJ</sub>  
<div id="mwzsj">

All statements in this section require implementation of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RYFYK</sub>  
<div id="ryfyk">

For the purposes of address translation, when Logical Address Tagging is enabled in a translation regime, bits\[59:56\] of the VA are ignored, and instead form a Logical Address Tag.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HYJDX</sub>  
<div id="hyjdx">

If all of the following are true, then the VA, bits\[63:60\], can be used to hold a PAC:

- Logical Address Tagging is enabled.

- Address tagging is disabled.

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pauth" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pauth">FEAT_PAuth</a> is implemented.

</div>

</div>
