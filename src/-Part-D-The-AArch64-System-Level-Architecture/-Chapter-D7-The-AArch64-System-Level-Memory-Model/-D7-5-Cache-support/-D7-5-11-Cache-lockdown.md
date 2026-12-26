##### ​D7.5.11 Cache lockdown

##### D7.5.11 Cache lockdown

The concept of an entry locked in a cache is allowed, but not architecturally defined. How lockdown is achieved is <span class="small">IMPLEMENTATION DEFINED</span> and might not be supported by:

- An implementation.

- Some memory attributes.

An unlocked entry in a cache might not remain in that cache. The architecture does not guarantee that an unlocked cache entry remains in the cache or remains incoherent with the rest of memory. Software must not assume that an unlocked item that remains in the cache remains dirty.

A locked entry in a cache is guaranteed to remain in that cache. The architecture does not guarantee that a locked cache entry remains incoherent with the rest of memory, that is, it might not remain dirty.

###### D7.5.11.1 The interaction of cache lockdown with cache maintenance instructions

The interaction of cache lockdown and cache maintenance instructions is <span class="small">IMPLEMENTATION DEFINED</span>. However, an architecturally-defined cache maintenance instruction on a locked cache line must comply with the following general rules:

- Cache maintenance operations to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#chdeeheig8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D7-The-AArch64-System-Level-Memory-Model/-D7-5-Cache-support/-D7-5-8-About-cache-maintenance-in-AArch64-state?lang=en#chdeeheig8">PoPA</a> affect cache entries regardless of lockdown status.

- The effect of the following instructions on locked cache entries is <span class="small">IMPLEMENTATION DEFINED</span>:

  - Cache clean by set/way, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-24-DC-CSW--Data-or-unified-Cache-line-Clean-by-Set-Way?lang=en#reg_aarch64_dc_csw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-24-DC-CSW--Data-or-unified-Cache-line-Clean-by-Set-Way?lang=en#reg_aarch64_dc_csw">DC CSW</a>.

  - Cache invalidate by set/way, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-37-DC-ISW--Data-or-unified-Cache-line-Invalidate-by-Set-Way?lang=en#reg_aarch64_dc_isw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-37-DC-ISW--Data-or-unified-Cache-line-Invalidate-by-Set-Way?lang=en#reg_aarch64_dc_isw">DC ISW</a>.

  - Cache clean and invalidate by set/way, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-20-DC-CISW--Data-or-unified-Cache-line-Clean-and-Invalidate-by-Set-Way?lang=en#reg_aarch64_dc_cisw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-20-DC-CISW--Data-or-unified-Cache-line-Clean-and-Invalidate-by-Set-Way?lang=en#reg_aarch64_dc_cisw">DC CISW</a>.

  - Instruction cache invalidate all, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-41-IC-IALLU--Instruction-Cache-Invalidate-All-to-PoU?lang=en#reg_aarch64_ic_iallu" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-41-IC-IALLU--Instruction-Cache-Invalidate-All-to-PoU?lang=en#reg_aarch64_ic_iallu">IC IALLU</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-42-IC-IALLUIS--Instruction-Cache-Invalidate-All-to-PoU--Inner-Shareable?lang=en#reg_aarch64_ic_ialluis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-42-IC-IALLUIS--Instruction-Cache-Invalidate-All-to-PoU--Inner-Shareable?lang=en#reg_aarch64_ic_ialluis">IC IALLUIS</a>.

  However, one of the following approaches must be adopted in all these cases:

  1.  If the instruction specified an invalidation, a locked entry is not invalidated from the cache.

  2.  If the instruction specified a clean it is <span class="small">IMPLEMENTATION DEFINED</span> whether locked entries are cleaned.

  3.  If an entry is locked down, or could be locked down, an <span class="small">IMPLEMENTATION DEFINED</span> Data Abort exception is generated, using the DFSC value defined for this purpose, see ISS encoding for an exception from a Data Abort.

  This permits a usage model for cache invalidate routines to operate on a large range of addresses by performing the required operation on the entire cache, without having to consider whether any cache entries are locked.

- The effect of the following instructions on locked cache entries is <span class="small">IMPLEMENTATION DEFINED</span>:

  - Cache clean by virtual address, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-25-DC-CVAC--Data-or-unified-Cache-line-Clean-by-VA-to-PoC?lang=en#reg_aarch64_dc_cvac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-25-DC-CVAC--Data-or-unified-Cache-line-Clean-by-VA-to-PoC?lang=en#reg_aarch64_dc_cvac">DC CVAC</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-28-DC-CVAP--Data-or-unified-Cache-line-Clean-by-VA-to-PoP?lang=en#reg_aarch64_dc_cvap" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-28-DC-CVAP--Data-or-unified-Cache-line-Clean-by-VA-to-PoP?lang=en#reg_aarch64_dc_cvap">DC CVAP</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-29-DC-CVAU--Data-or-unified-Cache-line-Clean-by-VA-to-PoU?lang=en#reg_aarch64_dc_cvau" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-29-DC-CVAU--Data-or-unified-Cache-line-Clean-by-VA-to-PoU?lang=en#reg_aarch64_dc_cvau">DC CVAU</a>.

  - Cache invalidate by virtual address, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-38-DC-IVAC--Data-or-unified-Cache-line-Invalidate-by-VA-to-PoC?lang=en#reg_aarch64_dc_ivac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-38-DC-IVAC--Data-or-unified-Cache-line-Invalidate-by-VA-to-PoC?lang=en#reg_aarch64_dc_ivac">DC IVAC</a>.

  - Cache clean and invalidate by virtual address, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-21-DC-CIVAC--Data-or-unified-Cache-line-Clean-and-Invalidate-by-VA-to-PoC?lang=en#reg_aarch64_dc_civac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-21-DC-CIVAC--Data-or-unified-Cache-line-Clean-and-Invalidate-by-VA-to-PoC?lang=en#reg_aarch64_dc_civac">DC CIVAC</a>.

  However, one of the following approaches must be adopted in all these cases:

  1.  If the instruction specified an invalidation, a locked entry is invalidated from the cache. For the clean and invalidate instructions, the entry must be cleaned before it is invalidated.

  2.  If the instruction specified an invalidation, a locked entry is not invalidated from the cache. If the instruction specified a clean it is <span class="small">IMPLEMENTATION DEFINED</span> whether locked entries are cleaned.

  3.  If an entry is locked down, or could be locked down, an <span class="small">IMPLEMENTATION DEFINED</span> Data Abort exception is generated, using the DFSC value defined for this purpose. See <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.

<!-- -->

In an implementation that includes EL2 enabled in the current Security state, if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TIDCP is set to 1, any exception relating to lockdown of an entry is routed to EL2.

> #### Note
>
> An implementation that uses an abort mechanism for entries that can be locked down but are not actually locked down must:
>
> - Document the <span class="small">IMPLEMENTATION DEFINED</span> instruction sequences that perform the required operations on entries that are not locked down.
>
> - Implement one of the other permitted alternatives for the locked entries.
>
> Arm recommends that, when possible, such <span class="small">IMPLEMENTATION DEFINED</span> instruction sequences use architecturally-defined instructions. This minimizes the number of customized instructions required.
>
> In addition, an implementation that uses an abort to handle cache maintenance instructions for entries that might be locked must provide a mechanism that ensures that no entries are locked in the cache.
>
> The reset setting of the cache must be that no cache entries are locked.

**D7.5.11.1.1 Additional cache functions for the implementation of lockdown**

An implementation can add additional cache maintenance functions for the handling of lockdown in the <span class="small">IMPLEMENTATION DEFINED</span> spaces reserved for Cache Lockdown, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-3-Moves-to-and-from-non-debug-System-registers--Special-purpose-registers/-D23-3-2-Reserved-encodings-for-IMPLEMENTATION-DEFINED-registers?lang=en#beicjbih" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-3-Moves-to-and-from-non-debug-System-registers--Special-purpose-registers/-D23-3-2-Reserved-encodings-for-IMPLEMENTATION-DEFINED-registers?lang=en#beicjbih">Reserved encodings for <span class="small">IMPLEMENTATION DEFINED</span> registers</a>.
