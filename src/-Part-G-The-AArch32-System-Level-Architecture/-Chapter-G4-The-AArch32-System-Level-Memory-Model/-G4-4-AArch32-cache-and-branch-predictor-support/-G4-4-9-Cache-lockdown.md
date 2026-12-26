##### ​G4.4.9 Cache lockdown

##### G4.4.9 Cache lockdown

The concept of an entry locked in a cache is allowed, but not architecturally defined. How lockdown is achieved is <span class="small">IMPLEMENTATION DEFINED</span> and might not be supported by:

- An implementation.

- Some memory attributes.

An unlocked entry in a cache might not remain in that cache. The architecture does not guarantee that an unlocked cache entry remains in the cache or remains incoherent with the rest of memory. Software must not assume that an unlocked item that remains in the cache remains dirty.

A locked entry in a cache is guaranteed to remain in that cache. The architecture does not guarantee that a locked cache entry remains incoherent with the rest of memory, that is, it might not remain dirty.

###### G4.4.9.1 The interaction of cache lockdown with cache maintenance instructions

The interaction of cache lockdown and cache maintenance instructions is <span class="small">IMPLEMENTATION DEFINED</span>. However, an architecturally-defined cache maintenance instruction on a locked cache line must comply with the following general rules:

- The effect of the following instructions on locked cache entries is <span class="small">IMPLEMENTATION DEFINED</span>:

  - Cache clean by set/way, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-43-DCCSW--Data-Cache-line-Clean-by-Set-Way?lang=en#reg_aarch32_dccsw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-43-DCCSW--Data-Cache-line-Clean-by-Set-Way?lang=en#reg_aarch32_dccsw">DCCSW</a>.

  - Cache invalidate by set/way, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-45-DCISW--Data-Cache-line-Invalidate-by-Set-Way?lang=en#reg_aarch32_dcisw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-45-DCISW--Data-Cache-line-Invalidate-by-Set-Way?lang=en#reg_aarch32_dcisw">DCISW</a>.

  - Cache clean and invalidate by set/way, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-45-DCISW--Data-Cache-line-Invalidate-by-Set-Way?lang=en#reg_aarch32_dcisw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-45-DCISW--Data-Cache-line-Invalidate-by-Set-Way?lang=en#reg_aarch32_dcisw">DCISW</a>.

  - Instruction cache invalidate all, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-80-ICIALLU--Instruction-Cache-Invalidate-All-to-PoU?lang=en#reg_aarch32_iciallu" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-80-ICIALLU--Instruction-Cache-Invalidate-All-to-PoU?lang=en#reg_aarch32_iciallu">ICIALLU</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-81-ICIALLUIS--Instruction-Cache-Invalidate-All-to-PoU--Inner-Shareable?lang=en#reg_aarch32_icialluis" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-81-ICIALLUIS--Instruction-Cache-Invalidate-All-to-PoU--Inner-Shareable?lang=en#reg_aarch32_icialluis">ICIALLUIS</a>.

  However, one of the following approaches must be adopted in all these cases:

  1.  If the instruction specified an invalidation, a locked entry is not invalidated from the cache.

  2.  If the instruction specified a clean it is <span class="small">IMPLEMENTATION DEFINED</span> whether locked entries are cleaned.

  3.  If an entry is locked down, or could be locked down, an <span class="small">IMPLEMENTATION DEFINED</span> Data Abort exception is generated, using the Fault status code defined for this purpose. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-17-AArch32-state-exception-descriptions/-G1-17-8-Data-Abort-exception?lang=en#cihfjgjh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-17-AArch32-state-exception-descriptions/-G1-17-8-Data-Abort-exception?lang=en#cihfjgjh">Data Abort exception</a>.

  This permits a usage model for cache invalidate routines to operate on a large range of addresses by performing the required operation on the entire cache, without having to consider whether any cache entries are locked.

The effect of the following instructions is <span class="small">IMPLEMENTATION DEFINED</span>:

- Cache clean by virtual address, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-41-DCCMVAC--Data-Cache-line-Clean-by-VA-to-PoC?lang=en#reg_aarch32_dccmvac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-41-DCCMVAC--Data-Cache-line-Clean-by-VA-to-PoC?lang=en#reg_aarch32_dccmvac">DCCMVAC</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-42-DCCMVAU--Data-Cache-line-Clean-by-VA-to-PoU?lang=en#reg_aarch32_dccmvau" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-42-DCCMVAU--Data-Cache-line-Clean-by-VA-to-PoU?lang=en#reg_aarch32_dccmvau">DCCMVAU</a>.

- Cache invalidate by virtual address, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-44-DCIMVAC--Data-Cache-line-Invalidate-by-VA-to-PoC?lang=en#reg_aarch32_dcimvac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-44-DCIMVAC--Data-Cache-line-Invalidate-by-VA-to-PoC?lang=en#reg_aarch32_dcimvac">DCIMVAC</a>.

- Cache clean and invalidate by virtual address, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-39-DCCIMVAC--Data-Cache-line-Clean-and-Invalidate-by-VA-to-PoC?lang=en#reg_aarch32_dccimvac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-39-DCCIMVAC--Data-Cache-line-Clean-and-Invalidate-by-VA-to-PoC?lang=en#reg_aarch32_dccimvac">DCCIMVAC</a>.

However, one of the following approaches must be adopted in all these cases:

1.  If the instruction specified an invalidation, a locked entry is invalidated from the cache. For the clean and invalidate instructions, the entry must be cleaned before it is invalidated.

2.  If the instruction specified an invalidation, a locked entry is not invalidated from the cache. If the instruction specified a clean it is <span class="small">IMPLEMENTATION DEFINED</span> whether locked entries are cleaned.

3.  If an entry is locked down, or could be locked down, an <span class="small">IMPLEMENTATION DEFINED</span> Data Abort exception is generated, using the Fault status code defined for this purpose. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr">DFSR</a> or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr">HSR</a>.

In an implementation that includes EL2, if <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TIDCP is set to 1, any exception relating to lockdown of an entry associated with Non-secure memory is routed to EL2.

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

**G4.4.9.1.1 Additional cache functions for the implementation of lockdown**

An implementation can add additional cache maintenance functions for the handling of lockdown in the <span class="small">IMPLEMENTATION DEFINED</span> space.
