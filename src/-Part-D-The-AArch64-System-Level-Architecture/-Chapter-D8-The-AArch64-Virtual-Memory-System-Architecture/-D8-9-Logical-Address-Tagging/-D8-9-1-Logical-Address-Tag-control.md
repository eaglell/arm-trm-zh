##### ​D8.9.1
Logical Address Tag control

##### D8.9.1 Logical Address Tag control

<div class="documents-inline-definition-list">

R <sub>TQHWL</sub>  
<div id="tqhwl">

For a stage 1 translation that supports a single VA range, all of the following determine whether Logical Address Tagging is enabled:

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.TBI*n*.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_no_address_tags" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_no_address_tags">FEAT_MTE_NO_ADDRESS_TAGS</a> is implemented, then <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.MTX*n*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SHNLM</sub>  
<div id="shnlm">

For a stage 1 translation that supports two VA ranges, all of the following determine whether Logical Address Tagging is enabled:

- For the lower address range:

  - <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.TBI0.

  - If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_no_address_tags" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_no_address_tags">FEAT_MTE_NO_ADDRESS_TAGS</a> is implemented, then <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.MTX0.

- For the upper address range:

  - <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.TBI1.

  - If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_no_address_tags" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_no_address_tags">FEAT_MTE_NO_ADDRESS_TAGS</a> is implemented, then <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.MTX1.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PXNMX</sub>  
<div id="pxnmx">

The TCR_ELx.TBI{n} bit, and if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_no_address_tags" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_no_address_tags">FEAT_MTE_NO_ADDRESS_TAGS</a> the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.MTX{n} bit, controls Logical Address Tagging whether or not the corresponding stage 1 translation is enabled.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QVQJP</sub>  
<div id="qvqjp">

When Address tagging is enabled for an address range, whether Logical Address Tagging is enabled has no effect on a PE other than for use in:

- Tag Checking.

- Access to Allocation Tags in memory.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NPYMC</sub>  
<div id="npymc">

If Logical Address Tagging is enabled and Address tagging is disabled then for an address translation, other than for an instruction fetch, bits\[59:56\] of the VA have all of the following properties:

- For a stage 1 translation that supports a single VA range, the bits are treated as `0b0000` in all of the following cases:

  - If the translation system is enabled, then when determining whether the address is out of range and therefore generates a Translation fault.

  - If the translation system is not enabled, then when determining whether the address is out of range and therefore generates an Address size fault.

- For a stage 1 translation that supports two VA ranges, the bits are treated as a sign-extension of VA bit\[55\] in all of the following cases:

  - If the translation system is enabled, then when determining whether the address is out of range and therefore generates a Translation fault.

  - If the translation system is not enabled, then when determining whether the address is out of range and therefore generates an Address size fault.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BBHPM</sub>  
<div id="bbhpm">

For the properties of VA bits\[59:56\] when Address tagging is enabled, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-8-Address-tagging?lang=en#mdsec_address_tagging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-8-Address-tagging?lang=en#mdsec_address_tagging">Address tagging</a>.

</div>

</div>

###### D8.9.1.1 Effect of Logical Address Tagging on address translation and cache maintenance instructions

<div class="documents-inline-definition-list">

R <sub>PKRBM</sub>  
<div id="pkrbm">

For the purpose of determining whether bits \[59:56\] hold a Logical Address Tag, all address translation instructions and cache maintenance instructions that perform address translation are treated as memory accesses.

</div>

</div>

###### D8.9.1.2 Effect of Logical Address Tagging on the PC

<div class="documents-inline-definition-list">

R <sub>WCTSR</sub>  
<div id="wctsr">

When an address is used as an instruction address and not for a data access, Logical Address Tagging is treated as disabled when loading an address into the PC in all of the following cases:

- A branch or procedure return within an Exception level.

- Taking an exception to an Exception level.

- Exception return to an Exception level.

- Exit from Debug state to an Exception level.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HTSLR</sub>  
<div id="htslr">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pauth" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pauth">FEAT_PAuth</a> is implemented, Logical Address Tagging is treated as disabled on execution of any of the following instructions that operate on a PAC field within an instruction address:

- `AUTI*`.

- `PACI*`.

- `XPACI`.

- `XPACLRI`.

</div>

</div>
