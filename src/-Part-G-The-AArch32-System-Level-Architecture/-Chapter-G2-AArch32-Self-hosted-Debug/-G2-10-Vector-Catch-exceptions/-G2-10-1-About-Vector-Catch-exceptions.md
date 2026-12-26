##### ​G2.10.1 About Vector Catch
exceptions

##### G2.10.1 About Vector Catch exceptions

Whenever the PE takes an exception, execution is forced to an address that is the *exception vector* for that exception. Vector catch permits a debugger to trap exceptions based on the exception vector, or based on the exception type associated with the exception vector, as follows:

- If the *address-matching* form of vector catch is implemented, the debugger can trap exceptions based on the exception vector.

- If the *exception-trapping* form of vector catch is implemented, the debugger can trap exceptions based on the exception type associated with the exception vector.

The architecture supports only these two forms of vector catch. Only one form can be implemented, and which is implemented is <span class="small">IMPLEMENTATION DEFINED</span>. The <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-8-DBGDEVID--Debug-Device-ID-register-0?lang=en#reg_aarch32_dbgdevid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-8-DBGDEVID--Debug-Device-ID-register-0?lang=en#reg_aarch32_dbgdevid">DBGDEVID</a> indicates which form is implemented.

Regardless of the form of vector catch implemented, a debugger enables Vector Catch exceptions for exception vectors or types by programming the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-25-DBGVCR--Debug-Vector-Catch-Register?lang=en#reg_aarch32_dbgvcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-25-DBGVCR--Debug-Vector-Catch-Register?lang=en#reg_aarch32_dbgvcr">DBGVCR</a>. This register contains *vector catch enable bits*. Each of these bits corresponds to a different vector. When a debugger sets a vector catch enable bit to 1, Vector Catch exceptions are enabled for the corresponding exception vector or type.

> #### Note
>
> EL2 using AArch64 or EL3 using AArch64 can enable Vector Catch exceptions for vectors by programming the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-10-DBGVCR32-EL2--Debug-Vector-Catch-Register?lang=en#reg_aarch64_dbgvcr32_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-10-DBGVCR32-EL2--Debug-Vector-Catch-Register?lang=en#reg_aarch64_dbgvcr32_el2">DBGVCR32_EL2</a>. The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-10-DBGVCR32-EL2--Debug-Vector-Catch-Register?lang=en#reg_aarch64_dbgvcr32_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-10-DBGVCR32-EL2--Debug-Vector-Catch-Register?lang=en#reg_aarch64_dbgvcr32_el2">DBGVCR32_EL2</a> is architecturally mapped to the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-25-DBGVCR--Debug-Vector-Catch-Register?lang=en#reg_aarch32_dbgvcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-25-DBGVCR--Debug-Vector-Catch-Register?lang=en#reg_aarch32_dbgvcr">DBGVCR</a>.

When Vector Catch exceptions are enabled for an exception vector, this is called an *enabled vector catch*. The set of exception vectors that Vector Catch exceptions are enabled for is called the *enabled vector catch set*.

If the form of vector catch implemented is the:

Address-matching form:  
The PE compares the virtual address of each instruction in the program flow with a subset of the enabled vector catch set.

If an address match occurs, a Vector Catch exception is generated when the instruction that caused the match is committed for execution.

Exception-trapping form  
Whenever the PE takes an exception, if the vector the exception is taken to is included in a subset of the enabled vector catch set, a Vector Catch exception is generated.

The Vector Catch exception is generated as part of entry to the exception, and must be taken before the PE either executes any instructions or takes any further exceptions.

The addresses that comprise the subset depend on whether EL3 is implemented and, for the:

- Address-matching form, the current Security state.

- Exception-trapping form, the Security state that the exception is handled in.

See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-3-Generation-of-Vector-Catch-exceptions?lang=en#bcgjdhih" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-3-Generation-of-Vector-Catch-exceptions?lang=en#bcgjdhih">Generation of Vector Catch exceptions</a>.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-1-About-Vector-Catch-exceptions?lang=en#tbl_bcgcjhga" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-1-About-Vector-Catch-exceptions?lang=en#tbl_bcgcjhga">Table G2-20</a> summarizes the differences between the address-matching and exception-trapping forms.

<div>

<table id="tbl_bcgcjhga">
<caption>Table G2-20 Differences in behavior of the address-matching and exception-trapping forms of vector catch</caption>
<thead>
<tr class="header">
<th>Address-matching</th>
<th>Exception-trapping</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p>An enabled vector catch generates a Vector Catch exception when an instruction that is fetched from the vector is committed for execution.</p>
<p>This means that spurious Vector Catch exceptions might occur, where the Vector Catch exception does not result from an exception entry, but is instead caused by a branch to the vector.</p>
<p>A branch to the vector might occur, for example, on a return from a nested exception or when simulating an exception entry.</p></td>
<td><p>An enabled vector catch generates a Vector Catch exception immediately after the PE takes the exception that is associated with the vector.</p>
<p>This means that Vector Catch exceptions always result from exception entry, and not from branches to exception vectors.</p></td>
</tr>
<tr class="even">
<td><p>A Vector Catch exception is generated as a result of an instruction fetch. This means that the Vector Catch exception has a priority relative to the other synchronous exceptions that result from an instruction fetch.</p>
<p><a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#mdsec_prioritization_of_synchronous_exceptions_taken_to_aarch64_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#mdsec_prioritization_of_synchronous_exceptions_taken_to_aarch64_state">Prioritization of Synchronous exceptions taken to AArch64 state</a> describes this prioritization.</p></td>
<td><p>A Vector Catch exception is generated as a result of an exception entry. This means that the Vector Catch exception is part of the exception that caused the Vector Catch exception. Therefore, the Vector Catch exception has no priority associated with it.</p>
<p>For this reason, Vector Catch exceptions are outside the scope of the prioritization that <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#mdsec_prioritization_of_synchronous_exceptions_taken_to_aarch64_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-5-Synchronous-exception-types?lang=en#mdsec_prioritization_of_synchronous_exceptions_taken_to_aarch64_state">Prioritization of Synchronous exceptions taken to AArch64 state</a> describes.</p></td>
</tr>
<tr class="odd">
<td><p>A Vector Catch exception can be preempted by another exception.</p>
<p>If this happens, the Vector Catch exception is generated again when the exception handler branches back to the vector.</p></td>
<td>Vector Catch exceptions must be taken before other exceptions.</td>
</tr>
<tr class="even">
<td>A Vector Catch exception can be generated as a result of an instruction fetch executed in any AArch32 mode except Hyp mode, including User mode.</td>
<td>Because a Vector Catch exception is generated as the result of an exception entry, the Vector Catch exception is only generated when the PE is in the AArch32 exception handling mode.</td>
</tr>
<tr class="odd">
<td>If <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TGE is 1, Vector Catch exceptions can be generated for User mode instruction fetches from Non-secure PL1 vectors.</td>
<td><p>If <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TGE is 1, Vector Catch exceptions are never generated in Non-secure state, because:</p>
<ul>
<li><p>Exceptions are routed away from Non-secure PL1 vectors, to PL2.</p></li>
<li><p>The architecture does not provide vector catch enable bits for the Hyp exception vectors.</p></li>
</ul></td>
</tr>
</tbody>
</table>

Table G2-20 Differences in behavior of the address-matching and exception-trapping forms of vector catch

</div>

Depending on the implementation, some vector catch enable bits in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-25-DBGVCR--Debug-Vector-Catch-Register?lang=en#reg_aarch32_dbgvcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-25-DBGVCR--Debug-Vector-Catch-Register?lang=en#reg_aarch32_dbgvcr">DBGVCR</a> might be <span class="small">RES0</span>. For example, if EL3 is not implemented or is implemented but is using AArch64, Monitor mode is not implemented, and so the enable bits for exception vectors for exceptions taken to Monitor mode are <span class="small">RES0</span>.

For more information on the vector catch enable bits that exist for different implementations, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-2-Exception-vectors-that-Vector-Catch-exceptions-can-be-enabled-for?lang=en#bcggcffb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-2-Exception-vectors-that-Vector-Catch-exceptions-can-be-enabled-for?lang=en#bcggcffb">Exception vectors that Vector Catch exceptions can be enabled for</a>.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-3-The-debug-exception-enable-controls?lang=en#d3babdceee" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-3-The-debug-exception-enable-controls?lang=en#d3babdceee">The debug exception enable controls</a> describes the enable controls for Vector Catch exceptions.
