##### ​D2.7.3 Exception syndrome information and
preferred return address

##### D2.7.3 Exception syndrome information and preferred return address

See the following:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-7-Breakpoint-Instruction-exceptions/-D2-7-3-Exception-syndrome-information-and-preferred-return-address?lang=en#bcgbjidd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-7-Breakpoint-Instruction-exceptions/-D2-7-3-Exception-syndrome-information-and-preferred-return-address?lang=en#bcgbjidd">Exception syndrome information</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-7-Breakpoint-Instruction-exceptions/-D2-7-3-Exception-syndrome-information-and-preferred-return-address?lang=en#bcgbabcc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-7-Breakpoint-Instruction-exceptions/-D2-7-3-Exception-syndrome-information-and-preferred-return-address?lang=en#bcgbabcc">Preferred return address</a>.

###### D2.7.3.1 Exception syndrome information

On taking a Breakpoint Instruction exception, the PE records information about the exception in the *Exception Syndrome Register* (ESR) at the Exception level the exception is taken to in <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>

> #### Note
>
> Breakpoint Instruction exceptions are the only debug exception that can be taken to EL3 using AArch64.

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-7-Breakpoint-Instruction-exceptions/-D2-7-3-Exception-syndrome-information-and-preferred-return-address?lang=en#tbl_bcghjgbi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-7-Breakpoint-Instruction-exceptions/-D2-7-3-Exception-syndrome-information-and-preferred-return-address?lang=en#tbl_bcghjgbi">Table D2-7</a> shows the information that the PE records.

<table id="tbl_bcghjgbi">
<caption>Table D2-7 Information recorded in the ESR_ELx</caption>
<thead>
<tr class="header">
<th><a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a> field</th>
<th>Information recorded in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-44-ESR-EL1--Exception-Syndrome-Register--EL1-?lang=en#reg_aarch64_esr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-44-ESR-EL1--Exception-Syndrome-Register--EL1-?lang=en#reg_aarch64_esr_el1">ESR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2">ESR_EL2</a>, or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-46-ESR-EL3--Exception-Syndrome-Register--EL3-?lang=en#reg_aarch64_esr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-46-ESR-EL3--Exception-Syndrome-Register--EL3-?lang=en#reg_aarch64_esr_el3">ESR_EL3</a>.</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><em>Exception Class</em>, EC</td>
<td><p>Whether the breakpoint instruction was executed in AArch64 state or AArch32 state. The PE sets this to:</p>
<ul>
<li><p><code>0x3C</code> for an A64 <code>BRK</code> instruction.</p></li>
<li><p><code>0x38</code> for an A32 or T32 <code>BKPT</code> instruction.  </p></li>
</ul></td>
</tr>
<tr class="even">
<td><em>Instruction Length</em>, IL</td>
<td><p>The PE sets this to:</p>
<ul>
<li><p>0 for a 16-bit T32 <code>BKPT</code> instruction.</p></li>
<li><p>1 for an A64 <code>BRK</code> instruction, or an A32 <code>BKPT</code> instruction.  </p></li>
</ul></td>
</tr>
<tr class="odd">
<td><em>Instruction Specific Syndrome</em>, ISS</td>
<td><dl>
<dt>ISS[24:16]</dt>
<dd>
<p><span class="small">RES0</span>.</p>
</dd>
<dt>ISS[15:0]</dt>
<dd>
<p>The PE copies the instruction Comment field value into here, zero extended as necessary.</p>
</dd>
</dl></td>
</tr>
</tbody>
</table>

Table D2-7 Information recorded in the ESR_ELx

> #### Note
>
> - If debug exceptions are routed to EL2, it is the exception that is routed, not the instruction that is trapped. Therefore, if a Breakpoint Instruction exception is routed to EL2, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2">ESR_EL2</a>.EC is set to the same value as if the exception was taken to EL1.
>
> - For information about how debug exceptions can be routed to EL2, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-2-Routing-debug-exceptions?lang=en#d2beicggig" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-2-Routing-debug-exceptions?lang=en#d2beicggig">Routing debug exceptions</a>.

###### D2.7.3.2 Preferred return address

The preferred return address is the address of the breakpoint instruction, not the next instruction. This is different to the behavior of other exception-generating instructions, like `SVC`.
