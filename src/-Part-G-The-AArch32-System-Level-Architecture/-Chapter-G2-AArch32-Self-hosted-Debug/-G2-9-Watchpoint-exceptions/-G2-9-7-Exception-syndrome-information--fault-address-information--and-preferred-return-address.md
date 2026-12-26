##### ​G2.9.7 Exception syndrome information,
fault address information, and preferred return address

##### G2.9.7 Exception syndrome information, fault address information, and preferred return address

See the following:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-7-Exception-syndrome-information--fault-address-information--and-preferred-return-address?lang=en#bcgddddi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-7-Exception-syndrome-information--fault-address-information--and-preferred-return-address?lang=en#bcgddddi">Exception syndrome information</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-7-Exception-syndrome-information--fault-address-information--and-preferred-return-address?lang=en#aa32_fault_address_information" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-7-Exception-syndrome-information--fault-address-information--and-preferred-return-address?lang=en#aa32_fault_address_information">Fault address information</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-7-Exception-syndrome-information--fault-address-information--and-preferred-return-address?lang=en#bcgffhaa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-7-Exception-syndrome-information--fault-address-information--and-preferred-return-address?lang=en#bcgffhaa">Preferred return address</a>.

###### G2.9.7.1 Exception syndrome information

The PE takes a Watchpoint exception as either:

- A Data Abort exception, if it is taken to PL1. In this case, it is taken to Abort mode.

- A Hyp trap exception, if it is taken to PL2 because <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TGE or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr">HDCR</a>.TDE is 1. In this case, it is taken to Hyp mode.

If the exception is taken to:

Abort mode  
The PE sets all of the following:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-14-DBGDSCRext--Debug-Status-and-Control-Register--External-View?lang=en#reg_aarch32_dbgdscrext" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-14-DBGDSCRext--Debug-Status-and-Control-Register--External-View?lang=en#reg_aarch32_dbgdscrext">DBGDSCRext</a>.MOE to `0b1010`, to indicate a Watchpoint exception.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr">DFSR</a>.CM to indicate whether a cache maintenance instruction caused the exception.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr">DFSR</a>.WnR to indicate whether the exception was generated on a read instruction or a write instruction.

In addition, if using the:

- Short-descriptor format, the PE sets <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr">DFSR</a>.FS to the code for a debug exception, `0b00010`, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr">DFSR</a>.Domain to an <span class="small">UNKNOWN</span> value.

- Long-descriptor format, the PE sets <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-47-DFSR--Data-Fault-Status-Register?lang=en#reg_aarch32_dfsr">DFSR</a>.STATUS to the code for a debug exception, `0b100010`.

Hyp mode  
The PE does all of the following:

- Records information about the exception in the *Hypervisor Syndrome Register*, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr">HSR</a>. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-7-Exception-syndrome-information--fault-address-information--and-preferred-return-address?lang=en#tbl_bcgeibif" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-7-Exception-syndrome-information--fault-address-information--and-preferred-return-address?lang=en#tbl_bcgeibif">Table G2-19</a>.

- Sets <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-14-DBGDSCRext--Debug-Status-and-Control-Register--External-View?lang=en#reg_aarch32_dbgdscrext" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-14-DBGDSCRext--Debug-Status-and-Control-Register--External-View?lang=en#reg_aarch32_dbgdscrext">DBGDSCRext</a>.MOE to `0b1010`, to indicate a Watchpoint exception.

<div>

<table id="tbl_bcgeibif">
<caption>Table G2-19 Information recorded in the HSR</caption>
<thead>
<tr class="header">
<th><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr">HSR</a> field</th>
<th>Information recorded</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><em>Exception Class</em>, EC</td>
<td>The PE sets this to the code for a Data Abort exception routed to Hyp mode, <code>0x24</code>.</td>
</tr>
<tr class="even">
<td><em>Instruction Length</em>, IL</td>
<td>The PE sets this to 1.</td>
</tr>
<tr class="odd">
<td><em>Instruction Specific Syndrome</em>, ISS</td>
<td><dl>
<dt>ISV[24]</dt>
<dd>
<p><em>Instruction Syndrome Valid</em> (ISV). The PE sets this to 0.</p>
</dd>
<dt>ISS[23:10]</dt>
<dd>
<p><span class="small">RES0</span>.</p>
</dd>
<dt>ISS[9]</dt>
<dd>
<p><em>External Abort type</em> (EA). The PE sets this to 0<code>.</code></p>
</dd>
<dt>ISS[8]</dt>
<dd>
<p><em>Cache Maintenance</em> (CM). The PE sets this to indicate whether a cache maintenance instruction caused the exception<span class="small">.</span></p>
</dd>
<dt>ISS[7]</dt>
<dd>
<p><span class="small">RES0</span> <code>.</code></p>
</dd>
<dt>ISS[6]</dt>
<dd>
<p><em>Write not Read</em> (WnR). The PE sets this to indicate whether the exception was generated on a read instruction or a write instruction<code>.</code></p>
</dd>
<dt>ISS[5:0]</dt>
<dd>
<p><em>Data Fault Status Code</em> (DFSC). The PE sets this to the code for a debug exception, <code>0b100010</code>.</p>
</dd>
</dl></td>
</tr>
</tbody>
</table>

Table G2-19 Information recorded in the HSR

</div>

> #### Note
>
> For information about how debug exceptions can be routed to PL2, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-2-Routing-debug-exceptions?lang=en#beicggig" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-2-Routing-debug-exceptions?lang=en#beicggig">Routing debug exceptions</a>.

###### G2.9.7.2 Fault address information

On a Watchpoint exception, the PE records an address in a *Fault Address Register* that the debugger can use to determine the memory location that triggered the watchpoint.

The Fault Address Register (FAR) used is one of the following:

- For a Watchpoint taken as an exception to Abort mode, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-46-DFAR--Data-Fault-Address-Register?lang=en#reg_aarch32_dfar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-46-DFAR--Data-Fault-Address-Register?lang=en#reg_aarch32_dfar">DFAR</a>.

- For a Watchpoint taken as an exception to Hyp mode, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-67-HDFAR--Hyp-Data-Fault-Address-Register?lang=en#reg_aarch32_hdfar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-67-HDFAR--Hyp-Data-Fault-Address-Register?lang=en#reg_aarch32_hdfar">HDFAR</a>.

- For a Watchpoint debug event that causes entry to Debug state, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar">EDWAR</a>.

In cases where one instruction triggers multiple watchpoints, only one address is recorded.

> #### Note
>
> If Debug state was entered from AArch32 state, then <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar">EDWAR</a>\[63:32\] is <span class="small">UNKNOWN</span> and must be ignored by the debugger.

In the following subsection, a *watchpointed address* is defined as any address for which at least one of the watchpoints generates a watchpoint match.

**G2.9.7.2.1 Address recorded for Watchpoint exceptions generated by data cache maintenance instructions**

For a watchpoint triggered by a Data Cache maintenance operation, the address recorded in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-46-DFAR--Data-Fault-Address-Register?lang=en#reg_aarch32_dfar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-46-DFAR--Data-Fault-Address-Register?lang=en#reg_aarch32_dfar">DFAR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-67-HDFAR--Hyp-Data-Fault-Address-Register?lang=en#reg_aarch32_hdfar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-67-HDFAR--Hyp-Data-Fault-Address-Register?lang=en#reg_aarch32_hdfar">HDFAR</a>, or <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar">EDWAR</a> is both:

- Any address accessed by the instruction.

- Within a naturally-aligned block of memory.

**G2.9.7.2.2 Address recorded for Watchpoint exceptions generated by instructions other than data cache maintenance instructions**

The address recorded in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-46-DFAR--Data-Fault-Address-Register?lang=en#reg_aarch32_dfar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-46-DFAR--Data-Fault-Address-Register?lang=en#reg_aarch32_dfar">DFAR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-67-HDFAR--Hyp-Data-Fault-Address-Register?lang=en#reg_aarch32_hdfar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-67-HDFAR--Hyp-Data-Fault-Address-Register?lang=en#reg_aarch32_hdfar">HDFAR</a>, or <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-51-EDWAR--External-Debug-Watchpoint-Address-Register?lang=en#reg_ext_edwar">EDWAR</a> is both:

- From the inclusive range between:

  - The lowest address accessed by the memory access or set of contiguous memory accesses that triggered the watchpoint.

  - The highest watchpointed address accessed by the memory access or set of contiguous memory accesses that triggered the watchpoint.

- Within a naturally-aligned block of memory that is all of the following:

  - A power-of-two size.

  - No larger than the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-40-DC-ZVA--Data-Cache-Zero-by-VA?lang=en#reg_aarch64_dc_zva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-40-DC-ZVA--Data-Cache-Zero-by-VA?lang=en#reg_aarch64_dc_zva">DC ZVA</a> block size.

  - Contains a watchpointed address accessed by the memory access or set of contiguous memory accesses that triggered the watchpoint.

  The size of the naturally-aligned block of memory is <span class="small">IMPLEMENTATION DEFINED</span>. There is no architectural means of discovering the size.

> <span class="documents-figcap"> Example G2-3 Address recorded for a watchpoint programmed on 0x8019 </span>
>
> <div>
>
> </div>
>
> A debugger programs a watchpoint to generate a Watchpoint exception on any access to the byte `0x8019`.
>
> An A32 load multiple instruction then loads nine registers starting from address `0x8004` upwards. This triggers the watchpoint.
>
> If the `DC ZVA` block size is:
>
> - 32 bytes, the address that the PE records must be between `0x8004` and `0x8019` inclusive.
>
> - 16 bytes, the address that the PE records must be between `0x8010` and `0x8019` inclusive.

###### G2.9.7.3 Preferred return address

The preferred return address of a Watchpoint exception is the address of the instruction that was not executed because the PE took the Watchpoint exception instead.

This means that the preferred return address is the address of the instruction that caused the exception.
