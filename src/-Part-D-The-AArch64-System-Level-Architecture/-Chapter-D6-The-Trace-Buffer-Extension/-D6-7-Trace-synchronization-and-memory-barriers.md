#### ​D6.7 Trace synchronization and memory
barriers

#### D6.7 Trace synchronization and memory barriers

<div class="documents-inline-definition-list">

R <sub>VLWDM</sub>  
<div id="vlwdm">

If, following a Context synchronization event CSE, the PE is executing in a Trace Prohibited region, a `DSB` with required access types of reads and write is executed in program order after a `TSB CSYNC` operation that is executed in the Trace Prohibited region in program order after CSE, then in addition to the requirements in this Manual, the `DSB` does not complete until all explicit memory accesses of the required access type made by the trace operations synchronized by the `TSB CSYNC` are Complete for the set of observers in the required Shareability domain.

See also <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-9-Trace-in-Debug-state?lang=en#mpxxn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-9-Trace-in-Debug-state?lang=en#mpxxn">R<sub>MPXXN</sub></a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DFHWV</sub>  
<div id="dfhwv">

An explicit read, explicit write, translation table walk, cache maintenance operation, or TLB invalidate operation M<sub>1</sub> will be Observed-by a read or a write RW<sub>2</sub> of a Location made by a trace operation t<sub>A</sub> relating to a traced instruction A if all of the following are true:

- A is executed in program-order after a Context synchronization event CSE.

- CSE is in program order after a Data Synchronization Barrier DSB.

- DSB does not complete before M<sub>1</sub> is complete.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NLHGN</sub>  
<div id="nlhgn">

In <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-7-Trace-synchronization-and-memory-barriers?lang=en#dfhwv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-7-Trace-synchronization-and-memory-barriers?lang=en#dfhwv">R<sub>DFHWV</sub></a>, CSE is required to allow A to be traced as a Speculative instruction before it is Canceled or Resolved. The equivalent rule for SPE does not require CSE as SPE cannot write profiling records to memory until the profiled operation is Canceled or Resolved. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-8-Trace-of-Speculative-execution?lang=en#mdsec_trace_speculation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-8-Trace-of-Speculative-execution?lang=en#mdsec_trace_speculation">Trace of Speculative execution</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JPPZZ</sub>  
<div id="jppzz">

For the indirect writes to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-6-TRBPTR-EL1--Trace-Buffer-Write-Pointer-Register?lang=en#reg_aarch64_trbptr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-6-TRBPTR-EL1--Trace-Buffer-Write-Pointer-Register?lang=en#reg_aarch64_trbptr_el1">TRBPTR_EL1</a> and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#trbsr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#trbsr_elx">TRBSR_ELx</a> that are made as a result of an External abort on a write of trace data to memory, the synchronization rules apply only after the write to memory has completed.

</div>

</div>
