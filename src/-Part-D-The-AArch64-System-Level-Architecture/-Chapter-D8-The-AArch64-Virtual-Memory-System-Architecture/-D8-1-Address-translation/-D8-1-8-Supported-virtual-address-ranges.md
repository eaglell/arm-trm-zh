##### ​D8.1.8 Supported virtual address
ranges

##### D8.1.8 Supported virtual address ranges

<div class="documents-inline-definition-list">

I <sub>YMKBT</sub>  
<div id="ymkbt">

The VA size is determined by configuring the stage 1 translation IA size.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-9-Input-address-size-configuration?lang=en#mdsec_input_address_size_configuration" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-9-Input-address-size-configuration?lang=en#mdsec_input_address_size_configuration">Input address size configuration</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HYPNC</sub>  
<div id="hypnc">

For the VMSAv8-64 translation system, the maximum VA size is one of the following:

- For a translation regime controlled by <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>, if the 4KB or 16KB translation granule is used, then one of the following:

  - If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.DS is 0, then 48 bits.

  - If the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.DS is 1, then 52 bits.

- For any translation regime, if the 64KB translation granule is used, then one of the following:

  - If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva">FEAT_LVA</a> is not implemented, then 48 bits.

  - If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva">FEAT_LVA</a> is implemented, then 52 bits.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XQGZR</sub>  
<div id="xqgzr">

For the VMSAv9-128 translation system, the maximum VA size is one of the following:

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3">FEAT_LVA3</a> is implemented, then 56 bits.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva">FEAT_LVA</a> is implemented and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3">FEAT_LVA3</a> is not implemented, then 52 bits.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva">FEAT_LVA</a> is not implemented, then 48 bits.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KRQBC</sub>  
<div id="krqbc">

Only stage 1 address translation in the EL1&0 and EL2&0 translation regimes support two VA ranges.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BXWQW</sub>  
<div id="bxwqw">

If a translation regime supports two VA ranges, then each VA range represents an independent mapping from IA to OA.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GZPNP</sub>  
<div id="gzpnp">

If a translation regime supports a single VA range, then all of the following apply:

- The maximum IA width is 56 bits.

- If the maximum VA size is 48 bits, then the maximum VA range is `0x0000_0000_0000_0000` to `0x0000_FFFF_FFFF_FFFF`.

- If the maximum VA size is 52 bits, then the maximum VA range is `0x0000_0000_0000_0000` to `0x000F_FFFF_FFFF_FFFF`.

- If the maximum VA size is 56 bits, then the maximum VA range is `0x0000_0000_0000_0000` to `0x00FF_FFFF_FFFF_FFFF`.

<!-- -->

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HYYQH</sub>  
<div id="hyyqh">

If a translation regime supports two VA ranges, then all of the following apply:

- The maximum IA width is 55 bits.

- IA bit\[55\] determines one of the following VA ranges:

  - If IA bit\[55\] is 0, the lower VA range is used.

  - If IA bit\[55\] is 1, the upper VA range is used.

- The maximum lower VA range is one of the following:

  - If the maximum VA size is 48 bits, then the maximum VA range is `0x0000_0000_0000_0000` to `0x0000_FFFF_FFFF_FFFF`.

  - If the maximum VA size is 52 bits, then the maximum VA range is `0x0000_0000_0000_0000` to `0x000F_FFFF_FFFF_FFFF`.

  - If the maximum VA size is 55 bits, then the maximum VA range is `0x0000_0000_0000_0000` to `0x007F_FFFF_FFFF_FFFF`.

- The maximum upper VA range is one of the following:

  - If the maximum VA size is 48 bits, then the maximum VA range is `0xFFFF_0000_0000_0000` to `0xFFFF_FFFF_FFFF_FFFF`.

  - If the maximum VA size is 52 bits, then the maximum VA range is `0xFFF0_0000_0000_0000` to `0xFFFF_FFFF_FFFF_FFFF`.

  - If the maximum VA size is 55 bits, then the maximum VA range is `0xFF80_0000_0000_0000` to `0xFFFF_FFFF_FFFF_FFFF`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CSSJN</sub>  
<div id="cssjn">

If the configured size of the upper VA range is less than the maximum, then all of the following apply:

- The range starting address is greater than the address used by the maximum VA size.

- The range ending address is `0xFFFF_FFFF_FFFF_FFFF`.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>THWTD</sub>  
<div id="thwtd">

A 48-bit VA range defines an address space of 256TB. A 52-bit VA range defines an address space of 4PB. A 56-bit VA range defines an address space of 64PB.

</div>

</div>
