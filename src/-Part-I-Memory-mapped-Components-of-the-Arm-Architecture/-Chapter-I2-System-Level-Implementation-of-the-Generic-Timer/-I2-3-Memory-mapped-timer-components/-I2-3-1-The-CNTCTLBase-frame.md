##### ​I2.3.1 The CNTCTLBase frame

##### I2.3.1 The CNTCTLBase frame

The <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#tbl_bgbihgid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#tbl_bgbihgid">CNTCTLBase</a> frame contains:

- An identification register for the features of the memory-mapped counter and timer implementation.

- Access controls for each <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#cegedbea" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#cegedbea">CNTBaseN</a> frame.

- A virtual offset register for frames that implement a virtual timer.

<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#tbl_bgbihgid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#tbl_bgbihgid">Table I2-3</a> shows the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#tbl_bgbihgid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#tbl_bgbihgid">CNTCTLBase</a> registers, in order of their offsets from the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#tbl_bgbihgid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#tbl_bgbihgid">CNTCTLBase</a> base address.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq">CNTFRQ</a> and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff">CNTVOFF</a> registers are also implemented in a System register interface to the Generic Timer.

<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions?lang=en#ext_generic_timer_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions?lang=en#ext_generic_timer_registers">Generic Timer memory-mapped register descriptions</a> describes each of these registers.

<div>

<table id="tbl_bgbihgid">
<caption>Table I2-3 CNTCTLBase memory map</caption>
<thead>
<tr class="header">
<th>Offset</th>
<th>Register</th>
<th>Type</th>
<th>Security<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_a"><sup>a</sup></a></th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0x000</code></td>
<td><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq">CNTFRQ</a><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_b"><sup>b</sup></a></td>
<td>RW</td>
<td>Restricted</td>
<td>Counter Frequency register.</td>
</tr>
<tr class="even">
<td><code>0x004</code></td>
<td><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-9-CNTNSAR--Counter-timer-Non-secure-Access-Register?lang=en#reg_ext_cntnsar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-9-CNTNSAR--Counter-timer-Non-secure-Access-Register?lang=en#reg_ext_cntnsar">CNTNSAR</a></td>
<td>RW</td>
<td>Restricted</td>
<td>Counter Non-Secure Access register.</td>
</tr>
<tr class="odd">
<td><code>0x008</code></td>
<td><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-16-CNTTIDR--Counter-timer-Timer-ID-Register?lang=en#reg_ext_cnttidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-16-CNTTIDR--Counter-timer-Timer-ID-Register?lang=en#reg_ext_cnttidr">CNTTIDR</a></td>
<td>RO</td>
<td>No restrictions</td>
<td>Counter Timer ID register.</td>
</tr>
<tr class="even">
<td><code>0x00C</code>- <code>0x03F</code></td>
<td>-</td>
<td><span class="small">RES0</span></td>
<td>-</td>
<td>Reserved.</td>
</tr>
<tr class="odd">
<td><code>0x040</code>+4<em>N</em><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_c" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_c"><sup>c</sup></a></td>
<td><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-1-CNTACR-n---Counter-timer-Access-Control-Registers--n---0---7?lang=en#reg_ext_cntacrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-1-CNTACR-n---Counter-timer-Access-Control-Registers--n---0---7?lang=en#reg_ext_cntacrn">CNTACR&lt;n&gt;</a></td>
<td>RW</td>
<td>Programmable<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_d" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_d"><sup>d</sup></a></td>
<td>Counter Access Control register <em>N</em>.</td>
</tr>
<tr class="even">
<td><code>0x060</code>- <code>0x07F</code></td>
<td>-</td>
<td><span class="small">RES0</span></td>
<td>-</td>
<td>Reserved.</td>
</tr>
<tr class="odd">
<td><p><code>0x080</code>+8<em>N</em><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_c" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_c"><sup>c</sup></a></p>
<p> </p></td>
<td><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-22-CNTVOFF-n---Counter-timer-Virtual-Offsets--n---0---7?lang=en#reg_ext_cntvoffn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-22-CNTVOFF-n---Counter-timer-Virtual-Offsets--n---0---7?lang=en#reg_ext_cntvoffn">CNTVOFF&lt;n&gt;</a>[31:0]<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_b"><sup>b</sup></a></td>
<td>RW<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_e" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_e"><sup>e</sup></a></td>
<td rowspan="2">Programmable<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_d" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_d"><sup>d</sup></a></td>
<td rowspan="2">Virtual Offset register <em>N</em>. If the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#cegedbea" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#cegedbea">CNTBaseN</a> frame has virtual timer capability then <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-22-CNTVOFF-n---Counter-timer-Virtual-Offsets--n---0---7?lang=en#reg_ext_cntvoffn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-22-CNTVOFF-n---Counter-timer-Virtual-Offsets--n---0---7?lang=en#reg_ext_cntvoffn">CNTVOFF&lt;n&gt;</a> is implemented as an RW register, otherwise its location is RAZ/WI.</td>
</tr>
<tr class="even">
<td><p><code>0x084</code>+8<em>N</em><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_c" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_c"><sup>c</sup></a></p>
<p> </p></td>
<td><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-22-CNTVOFF-n---Counter-timer-Virtual-Offsets--n---0---7?lang=en#reg_ext_cntvoffn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-22-CNTVOFF-n---Counter-timer-Virtual-Offsets--n---0---7?lang=en#reg_ext_cntvoffn">CNTVOFF&lt;n&gt;</a>[63:32]<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_b"><sup>b</sup></a></td>
<td>RW<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_e" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#fn_tbl_bgbihgid_e"><sup>e</sup></a></td>
</tr>
<tr class="odd">
<td><code>0x0C0</code>-<code>0x0FC</code></td>
<td>-</td>
<td><span class="small">RES0</span></td>
<td>-</td>
<td>Reserved.</td>
</tr>
<tr class="even">
<td><code>0x100</code>-<code>0x7FC</code></td>
<td>-</td>
<td>-</td>
<td>-</td>
<td><span class="small">IMPLEMENTATION DEFINED</span>.</td>
</tr>
<tr class="odd">
<td><code>0x800</code>-<code>0xFBC</code></td>
<td>-</td>
<td><span class="small">RES0</span></td>
<td>-</td>
<td>Reserved.</td>
</tr>
<tr class="even">
<td><code>0xFC0</code>-<code>0xFCF</code></td>
<td>-</td>
<td>-</td>
<td>-</td>
<td><span class="small">IMPLEMENTATION DEFINED</span>.</td>
</tr>
<tr class="odd">
<td><code>0xFD0</code>- <code>0xFFC</code></td>
<td><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-23-CounterID-n---Counter-ID-registers--n---0---11?lang=en#reg_ext_counteridn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-23-CounterID-n---Counter-ID-registers--n---0---11?lang=en#reg_ext_counteridn">CounterID&lt;n&gt;</a></td>
<td>RO</td>
<td>No restrictions</td>
<td>Counter ID registers 0-11.</td>
</tr>
</tbody>
</table>

Table I2-3 CNTCTLBase memory map

<div>

<span id="fn_tbl_bgbihgid_a">a.</span> Access security restrictions in an implementation with multiple Security states. See the individual register descriptions and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-9-CNTNSAR--Counter-timer-Non-secure-Access-Register?lang=en#reg_ext_cntnsar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-9-CNTNSAR--Counter-timer-Non-secure-Access-Register?lang=en#reg_ext_cntnsar">CNTNSAR</a> for details on the restrictions. In an implementation that supports only a single Security state all registers are accessible as shown in the *Type* column.

<span id="fn_tbl_bgbihgid_b">b.</span> These registers are also defined in the System register interface to the Generic Timer, and therefore are also described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers?lang=en#aarch64_generic_timer_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers?lang=en#aarch64_generic_timer_registers">Generic Timer registers</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers?lang=en#aarch32_generic_timer_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers?lang=en#aarch32_generic_timer_registers">Generic Timer registers</a>. The bit assignments of the registers are identical in the System register interface and in the memory-mapped system level interface.

<span id="fn_tbl_bgbihgid_c">c.</span> Implemented for each value of *N* from 0 to 7 for which a <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#cegedbea" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#cegedbea">CNTBaseN</a> frame is implemented.

<span id="fn_tbl_bgbihgid_d">d.</span> The <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-9-CNTNSAR--Counter-timer-Non-secure-Access-Register?lang=en#reg_ext_cntnsar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-9-CNTNSAR--Counter-timer-Non-secure-Access-Register?lang=en#reg_ext_cntnsar">CNTNSAR</a> determines the Non-secure accessibility of the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-1-CNTACR-n---Counter-timer-Access-Control-Registers--n---0---7?lang=en#reg_ext_cntacrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-1-CNTACR-n---Counter-timer-Access-Control-Registers--n---0---7?lang=en#reg_ext_cntacrn">CNTACR&lt;n&gt;</a> and the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff">CNTVOFF</a>\<n\> in the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#tbl_bgbihgid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-1-The-CNTCTLBase-frame?lang=en#tbl_bgbihgid">CNTCTLBase</a> frame. For more information, see the register descriptions.

<span id="fn_tbl_bgbihgid_e">e.</span> Address is reserved, RAZ/WI if register not implemented.

</div>

</div>

All implementations of the Generic Timer include the virtual counter. Therefore, conceptually, all implementations include the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff">CNTVOFF</a> register that defines the virtual offset between the physical count and the virtual count. If a memory-mapped Generic Timer component does not distinguish between real time and virtual time, then it can implement <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff">CNTVOFF</a> as RAZ/WI. Otherwise <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff">CNTVOFF</a> is an RW register, and Arm strongly recommends that the system only permits access to <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff">CNTVOFF</a> from EL2 or higher.
