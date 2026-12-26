##### ​G2.10.5 Exception syndrome information and
preferred return address for a Vector Catch exception

##### G2.10.5 Exception syndrome information and preferred return address for a Vector Catch exception

See the following:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-5-Exception-syndrome-information-and-preferred-return-address-for-a-Vector-Catch-exception?lang=en#bcgbafdf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-5-Exception-syndrome-information-and-preferred-return-address-for-a-Vector-Catch-exception?lang=en#bcgbafdf">Exception syndrome information for a Vector Catch exception</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-5-Exception-syndrome-information-and-preferred-return-address-for-a-Vector-Catch-exception?lang=en#bcghbiab" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-5-Exception-syndrome-information-and-preferred-return-address-for-a-Vector-Catch-exception?lang=en#bcghbiab">Preferred return address for a Vector Catch exception</a>.

> #### Note
>
> Usually, the term *exception syndrome* is used only for exceptions taken to Hyp mode, or to AArch64 state. The referenced section uses the term more generally, to include exception information reported in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-103-IFSR--Instruction-Fault-Status-Register?lang=en#reg_aarch32_ifsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-103-IFSR--Instruction-Fault-Status-Register?lang=en#reg_aarch32_ifsr">IFSR</a>.

###### G2.10.5.1 Exception syndrome information for a Vector Catch exception

The PE takes a Vector Catch exception as either:

- A Prefetch Abort exception if it is taken to PL1. In this case, it is taken to Abort mode.

- A Hyp trap exception, if it is taken to PL2 because <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TGE or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-32-HDCR--Hyp-Debug-Control-Register?lang=en#reg_aarch32_hdcr">HDCR</a>.TDE is 1. In this case, it is taken to Hyp mode.

If the exception is taken to:

PL1 Abort mode  
The PE sets all of the following:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-103-IFSR--Instruction-Fault-Status-Register?lang=en#reg_aarch32_ifsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-103-IFSR--Instruction-Fault-Status-Register?lang=en#reg_aarch32_ifsr">IFSR</a>.FS to the code for a debug exception, `0b00010`.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-14-DBGDSCRext--Debug-Status-and-Control-Register--External-View?lang=en#reg_aarch32_dbgdscrext" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-14-DBGDSCRext--Debug-Status-and-Control-Register--External-View?lang=en#reg_aarch32_dbgdscrext">DBGDSCRext</a>.MOE to `0b0101`, to indicate a Vector Catch exception.

- The <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-102-IFAR--Instruction-Fault-Address-Register?lang=en#reg_aarch32_ifar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-102-IFAR--Instruction-Fault-Address-Register?lang=en#reg_aarch32_ifar">IFAR</a> with an <span class="small">UNKNOWN</span> value.

PL2 Hyp mode  
The PE does all of the following:

- Records information about the exception in the *Hypervisor Syndrome Register*, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr">HSR</a>. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-5-Exception-syndrome-information-and-preferred-return-address-for-a-Vector-Catch-exception?lang=en#tbl_bcgdafag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-5-Exception-syndrome-information-and-preferred-return-address-for-a-Vector-Catch-exception?lang=en#tbl_bcgdafag">Table G2-26</a>.

- Sets <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-14-DBGDSCRext--Debug-Status-and-Control-Register--External-View?lang=en#reg_aarch32_dbgdscrext" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-14-DBGDSCRext--Debug-Status-and-Control-Register--External-View?lang=en#reg_aarch32_dbgdscrext">DBGDSCRext</a>.MOE to `0b0101`, to indicate a Vector Catch exception.

- Sets the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-68-HIFAR--Hyp-Instruction-Fault-Address-Register?lang=en#reg_aarch32_hifar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-68-HIFAR--Hyp-Instruction-Fault-Address-Register?lang=en#reg_aarch32_hifar">HIFAR</a> to an unknown value.

<div>

<table id="tbl_bcgdafag">
<caption>Table G2-26 Information recorded in the HSR</caption>
<thead>
<tr class="header">
<th><a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr">HSR</a> field</th>
<th>Information recorded</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><em>Exception Class</em>, EC</td>
<td>The PE sets this to the code for a Prefetch Abort exception routed to Hyp mode, <code>0x20</code>.</td>
</tr>
<tr class="even">
<td><em>Instruction Length</em>, IL</td>
<td>The PE sets this to 1.</td>
</tr>
<tr class="odd">
<td><em>Instruction Specific Syndrome</em>, ISS</td>
<td><dl>
<dt>ISS[24:10]</dt>
<dd>
<p><span class="small">RES0</span>.</p>
</dd>
<dt>ISS[9]</dt>
<dd>
<p><em>External Abort type</em> (EA). The PE sets this to 0<code>.</code></p>
</dd>
<dt>ISS[8:6]</dt>
<dd>
<p><span class="small">RES0</span>.</p>
</dd>
<dt>ISS[5:0]</dt>
<dd>
<p><em>Instruction Fault Status Code</em> (IFSC). The PE sets this to the code for a debug exception, <code>0b100010</code>.</p>
</dd>
</dl></td>
</tr>
</tbody>
</table>

Table G2-26 Information recorded in the HSR

</div>

> #### Note
>
> For information about how debug exceptions can be routed to PL2, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-2-Routing-debug-exceptions?lang=en#beicggig" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-2-Routing-debug-exceptions?lang=en#beicggig">Routing debug exceptions</a>.

###### G2.10.5.2 Preferred return address for a Vector Catch exception

The preferred return address of a Vector Catch exceptions is the address of the instruction that was not executed because the PE took the Vector Catch exception instead.

This means that the preferred return address is the exception vector. This is true regardless of whether the address-matching form or the exception trapping form is implemented.
