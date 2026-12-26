##### ​D8.17.8 Broadcast TLB maintenance

##### D8.17.8 Broadcast TLB maintenance

<div class="documents-inline-definition-list">

R <sub>THTWM</sub>  
<div id="thtwm">

If all of the following apply, then a TLB maintenance instruction executed by a PE in an Exception level that is using AArch64 can affect a PE that executes the same Exception level using AArch32:

- The PE lies within the target Shareability domain of the TLB maintenance instruction.

- If VA matching is required, then the VA is `0x0000_FFFF_FFFF` or lower in the memory map.

- If ASID matching is required, then one of the following:

  - If the PE using AArch64 is using an 8-bit ASID, then the ASIDs match.

  - If the PE using AArch64 is using a 16-bit ASID and the top 8 bits of the 16-bit ASID are zero, then the ASIDs match.

- If VMID matching is required, then one of the following:

  - If the PE using AArch64 is using an 8-bit VMID, then the VMIDs match.

  - If the PE using AArch64 is using a 16-bit VMID and the top 8 bits of the 16-bit VMID are zero, then the VMIDs match.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VYLVH</sub>  
<div id="vylvh">

If all of the following apply, then a TLB maintenance instruction executed by a PE in an Exception level that is using AArch32 can affect a PE that executes the same Exception level using AArch64:

- The PE lies within the same Inner Shareable Shareability domain of the TLB maintenance instruction.

- If VA matching is required, then when the supplied VA is zero-extended, the VAs match.

- If IPA matching is required, then when the supplied IPA is zero-extended, the IPAs match.

- If ASID matching is required, then one of the following:

  - If the PE using AArch64 is using an 8-bit ASID, then the ASIDs match.

  - If the PE using AArch64 is using a 16-bit ASID, then when the supplied ASID is zero-extended, then the ASIDs match.

- If VMID matching is required, then one of the following:

  - If the PE using AArch64 is using an 8-bit VMID, then the VMIDs match.

  - If the PE using AArch64 is using a 16-bit VMID, then when the supplied VMID is zero-extended, the VMIDs match.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WMNBC</sub>  
<div id="wmnbc">

If a PE with EL3 using AArch32 issues a broadcast AArch32 TLB maintenance instruction affecting entries in Secure state, then the instruction is not required to affect one or more of the following in the Inner Shareable domain:

- The EL3 translation regime of the PEs with EL3 using AArch64.

- If EL2 is disabled, then the EL1&0 translation regime of the PEs with EL3 using AArch64, regardless of whether the EL1&0 translation regime is using AArch64 or AArch32.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SLJFD</sub>  
<div id="sljfd">

If a PE with EL3 using AArch64 issues a broadcast AArch64 TLB maintenance instruction affecting EL3 entries, then the instruction is not required to affect the EL3 translation regime of the PEs with EL3 using AArch32 in the Inner Shareable domain.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GKQML</sub>  
<div id="gkqml">

If a PE with EL3 using AArch64 issues a broadcast AArch64 TLB maintenance instruction affecting Secure EL1 entries, then the instruction is not required to affect the EL3 translation regime of the PEs with EL3 using AArch32 in the Inner Shareable domain.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XMZFH</sub>  
<div id="xmzfh">

In all of the following cases, a broadcast TLB maintenance instruction is not required to perform any invalidation on the recipient PE within the target Shareability domain:

- A TLB maintenance instruction specifying a VA and affecting one of the following translation regimes is broadcast from a PE using one translation granule size for that translation regime to a PE using a different translation granule size for that VA in the same translation regime:

  - The EL2 translation regime.

  - The EL2&0 translation regime.

  - The EL3 translation regime.

- A TLB maintenance instruction specifying a VA and affecting the EL1&0 translation regime is broadcast from a PE using a stage 1 translation granule size for that translation regime to a PE using EL1 and a different stage 1 translation granule size for that VA.

- If EL2 is enabled, then a TLB maintenance instruction specifying a VA and affecting the EL1&0 translation regime is broadcast from a PE using a stage 2 translation granule size to a PE using a different stage 2 translation granule size.

- If EL2 is enabled, then a TLB maintenance instruction specifying an IPA and affecting the EL1&0 translation regime is broadcast from a PE using a stage 2 translation granule size to a PE using a different stage 2 translation granule size.

- A TLB maintenance instruction specifying a range of VAs or IPAs is broadcast from one PE to a PE that does not support the TLB range-based operations.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YNPVV</sub>  
<div id="ynpvv">

The set of Requesters containing TLBs that support TLB range-based operations is defined by the system architecture.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WHFDZ</sub>  
<div id="whfdz">

Arm strongly recommends that within an Inner Shareable domain, all PEs support the same set of broadcast TLB range maintenance instructions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TVMHK</sub>  
<div id="tvmhk">

If an Armv7 PE is in the same Inner Shareable domain as an Armv8 PE, and the Armv8 PE issues a broadcast TLB maintenance instruction that is not defined in Armv7, then that instruction is not required to affect the TLBs of the Armv7 PE.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FSWKY</sub>  
<div id="fswky">

All of the following TLB maintenance instructions are added to the Armv8 T32 and A32 instruction sets, and do not exist in Armv7:

- For stage 1 translations, all of the following instructions that operate on TLB entries for the final level of translation table walk:

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-160-TLBIMVALIS--TLB-Invalidate-by-VA--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbimvalis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-160-TLBIMVALIS--TLB-Invalidate-by-VA--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbimvalis">TLBIMVALIS</a>.

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-153-TLBIMVAALIS--TLB-Invalidate-by-VA--All-ASID--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbimvaalis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-153-TLBIMVAALIS--TLB-Invalidate-by-VA--All-ASID--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbimvaalis">TLBIMVAALIS</a>.

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-159-TLBIMVALHIS--TLB-Invalidate-by-VA--Last-level--Hyp-mode--Inner-Shareable?lang=en#reg_aarch32_tlbimvalhis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-159-TLBIMVALHIS--TLB-Invalidate-by-VA--Last-level--Hyp-mode--Inner-Shareable?lang=en#reg_aarch32_tlbimvalhis">TLBIMVALHIS</a>.

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-157-TLBIMVAL--TLB-Invalidate-by-VA--Last-level?lang=en#reg_aarch32_tlbimval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-157-TLBIMVAL--TLB-Invalidate-by-VA--Last-level?lang=en#reg_aarch32_tlbimval">TLBIMVAL</a>.

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-152-TLBIMVAAL--TLB-Invalidate-by-VA--All-ASID--Last-level?lang=en#reg_aarch32_tlbimvaal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-152-TLBIMVAAL--TLB-Invalidate-by-VA--All-ASID--Last-level?lang=en#reg_aarch32_tlbimvaal">TLBIMVAAL</a>.

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-158-TLBIMVALH--TLB-Invalidate-by-VA--Last-level--Hyp-mode?lang=en#reg_aarch32_tlbimvalh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-158-TLBIMVALH--TLB-Invalidate-by-VA--Last-level--Hyp-mode?lang=en#reg_aarch32_tlbimvalh">TLBIMVALH</a>.

- For stage 2 translations, all of the following instructions that operate by IPA on TLB entries:

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-146-TLBIIPAS2IS--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Inner-Shareable?lang=en#reg_aarch32_tlbiipas2is" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-146-TLBIIPAS2IS--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Inner-Shareable?lang=en#reg_aarch32_tlbiipas2is">TLBIIPAS2IS</a>.

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-148-TLBIIPAS2LIS--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbiipas2lis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-148-TLBIIPAS2LIS--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Last-level--Inner-Shareable?lang=en#reg_aarch32_tlbiipas2lis">TLBIIPAS2LIS</a>.

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-145-TLBIIPAS2--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2?lang=en#reg_aarch32_tlbiipas2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-145-TLBIIPAS2--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2?lang=en#reg_aarch32_tlbiipas2">TLBIIPAS2</a>.

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-147-TLBIIPAS2L--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Last-level?lang=en#reg_aarch32_tlbiipas2l" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-147-TLBIIPAS2L--TLB-Invalidate-by-Intermediate-Physical-Address--Stage-2--Last-level?lang=en#reg_aarch32_tlbiipas2l">TLBIIPAS2L</a>.

</div>

</div>
