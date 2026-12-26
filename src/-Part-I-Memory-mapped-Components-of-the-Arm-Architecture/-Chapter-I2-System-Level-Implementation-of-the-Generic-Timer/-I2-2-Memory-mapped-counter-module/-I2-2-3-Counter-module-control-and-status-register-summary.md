##### ​I2.2.3 Counter module control and status
register summary

##### I2.2.3 Counter module control and status register summary

The Counter module control and status registers are memory-mapped registers in the following register memory *frames*:

- A control frame, with base address <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_chdbeaba" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_chdbeaba">CNTControlBase</a>.

- A status frame, with base address <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_babbbejj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_babbbejj">CNTReadBase</a>.

Each of these register memory frames is in its own <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#cegjhbgi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#cegjhbgi">memory page</a> or <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#cegbgjhc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#cegbgjhc">memory protection region</a>, and the frame base address points to the start of this region. Each base address must be aligned to the size of the translation granule or protection granule.

> #### Note
>
> Each frame of a memory-mapped Generic Timer takes the name of its base address.

In each register memory frame, the memory at offset `0xFD0`-`0xFFF` is reserved for twelve 32-bit <span class="small">IMPLEMENTATION DEFINED</span> ID registers, see the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-23-CounterID-n---Counter-ID-registers--n---0---11?lang=en#reg_ext_counteridn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-23-CounterID-n---Counter-ID-registers--n---0---11?lang=en#reg_ext_counteridn">CounterID&lt;n&gt;</a> register descriptions for more information.

> #### Note
>
> The Arm architecture requires memory-mapped peripherals to be little-endian, and therefore the counter is little-endian.

In an implementation with multiple physical address spaces, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_chdbeaba" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_chdbeaba">CNTControlBase</a> is only accessible by accesses from the most secure physical address space. For example, in a system with Secure and Non-secure memory maps, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_chdbeaba" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_chdbeaba">CNTControlBase</a> is only accessible by Secure accesses. For example, in a system with <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_chdbeaba" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_chdbeaba">CNTControlBase</a> is only accessible by Root accesses.

<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_chdbeaba" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_chdbeaba">Table I2-1</a> shows the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_chdbeaba" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_chdbeaba">CNTControlBase</a> control registers, in order of their offsets from the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_chdbeaba" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_chdbeaba">CNTControlBase</a> base address, for an implementation that includes registers in the <span class="small">IMPLEMENTATION DEFINED</span> register space `0x0C0`-`0x0FC`, and also has fewer than 39 <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-6-CNTFID-n---Counter-Frequency-IDs--n---0--n---1---1003?lang=en#reg_ext_cntfidn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-6-CNTFID-n---Counter-Frequency-IDs--n---0--n---1---1003?lang=en#reg_ext_cntfidn">CNTFID&lt;n&gt;</a> registers. <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-1-Control-of-counter-resolution-and-increment?lang=en#babcdibi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-1-Control-of-counter-resolution-and-increment?lang=en#babcdibi">The Frequency modes table</a> describes how this memory map differs if more <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-6-CNTFID-n---Counter-Frequency-IDs--n---0--n---1---1003?lang=en#reg_ext_cntfidn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-6-CNTFID-n---Counter-Frequency-IDs--n---0--n---1---1003?lang=en#reg_ext_cntfidn">CNTFID&lt;n&gt;</a> registers are implemented.

<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions?lang=en#ext_generic_timer_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions?lang=en#ext_generic_timer_registers">Generic Timer memory-mapped register descriptions</a> describes each of these registers.

<div>

<table id="tbl_chdbeaba">
<caption>Table I2-1 CNTControlBase memory map</caption>
<thead>
<tr class="header">
<th>Offset</th>
<th>Name</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>0x000</code></td>
<td><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-2-CNTCR--Counter-Control-Register?lang=en#reg_ext_cntcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-2-CNTCR--Counter-Control-Register?lang=en#reg_ext_cntcr">CNTCR</a></td>
<td>RW</td>
<td>Counter Control Register.</td>
</tr>
<tr class="even">
<td><code>0x004</code></td>
<td><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-15-CNTSR--Counter-Status-Register?lang=en#reg_ext_cntsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-15-CNTSR--Counter-Status-Register?lang=en#reg_ext_cntsr">CNTSR</a></td>
<td>RO</td>
<td>Counter Status Register.</td>
</tr>
<tr class="odd">
<td><code>0x008</code></td>
<td><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-3-CNTCV--Counter-Count-Value-register?lang=en#reg_ext_cntcv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-3-CNTCV--Counter-Count-Value-register?lang=en#reg_ext_cntcv">CNTCV</a>[31:0]</td>
<td>RW</td>
<td rowspan="2">Counter Count Value register.</td>
</tr>
<tr class="even">
<td><code>0x00C</code></td>
<td><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-3-CNTCV--Counter-Count-Value-register?lang=en#reg_ext_cntcv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-3-CNTCV--Counter-Count-Value-register?lang=en#reg_ext_cntcv">CNTCV</a>[63:32]</td>
<td>RW</td>
</tr>
<tr class="odd">
<td><code>0x010</code></td>
<td><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-14-CNTSCR--Counter-Scale-Register?lang=en#reg_ext_cntscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-14-CNTSCR--Counter-Scale-Register?lang=en#reg_ext_cntscr">CNTSCR</a><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#fn_tbl_chdbeaba_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#fn_tbl_chdbeaba_a"><sup>a</sup></a></td>
<td>RW</td>
<td>Counter Scale Register.</td>
</tr>
<tr class="even">
<td><code>0x014</code>-<code>0x018</code></td>
<td>-</td>
<td><span class="small">RES0</span></td>
<td>Reserved.</td>
</tr>
<tr class="odd">
<td><code>0x01C</code></td>
<td><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-8-CNTID--Counter-Identification-Register?lang=en#reg_ext_cntid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-8-CNTID--Counter-Identification-Register?lang=en#reg_ext_cntid">CNTID</a><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#fn_tbl_chdbeaba_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#fn_tbl_chdbeaba_a"><sup>a</sup></a></td>
<td>RO</td>
<td>Counter Identification Register.</td>
</tr>
<tr class="even">
<td><code>0x020</code></td>
<td><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-5-CNTFID0--Counter-Frequency-ID?lang=en#reg_ext_cntfid0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-5-CNTFID0--Counter-Frequency-ID?lang=en#reg_ext_cntfid0">CNTFID0</a></td>
<td>RO or RW</td>
<td rowspan="3"><p>Frequency modes table, and end marker.</p>
<p>For more information, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-1-Control-of-counter-resolution-and-increment?lang=en#babcdibi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-1-Control-of-counter-resolution-and-increment?lang=en#babcdibi">The Frequency modes table</a>.</p></td>
</tr>
<tr class="odd">
<td><code>0x020</code>+4<em>n</em></td>
<td><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-6-CNTFID-n---Counter-Frequency-IDs--n---0--n---1---1003?lang=en#reg_ext_cntfidn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-6-CNTFID-n---Counter-Frequency-IDs--n---0--n---1---1003?lang=en#reg_ext_cntfidn">CNTFID&lt;n&gt;</a></td>
<td>RO or RW</td>
</tr>
<tr class="even">
<td><code>0x024</code>+4<em>n</em></td>
<td>-</td>
<td>RO or RW, RAZ</td>
</tr>
<tr class="odd">
<td>(<code>0x028</code>+4<em>n</em>)-<code>0x0BC</code></td>
<td>-</td>
<td>RO, <span class="small">RES0</span></td>
<td>Reserved.</td>
</tr>
<tr class="even">
<td><code>0x0C0</code>-<code>0x0FC</code></td>
<td>-</td>
<td><span class="small">IMPLEMENTATION DEFINED</span></td>
<td>Reserved for <span class="small">IMPLEMENTATION DEFINED</span> registers.</td>
</tr>
<tr class="odd">
<td><code>0x100</code>-<code>0xFCC</code></td>
<td>-</td>
<td>RO, <span class="small">RES0</span></td>
<td>Reserved.</td>
</tr>
<tr class="even">
<td><code>0xFD0</code>-<code>0xFFC</code></td>
<td><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-23-CounterID-n---Counter-ID-registers--n---0---11?lang=en#reg_ext_counteridn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-23-CounterID-n---Counter-ID-registers--n---0---11?lang=en#reg_ext_counteridn">CounterID&lt;n&gt;</a></td>
<td>RO</td>
<td>Counter ID registers 0-11.</td>
</tr>
</tbody>
</table>

Table I2-1 CNTControlBase memory map

<div>

<span id="fn_tbl_chdbeaba_a">a.</span> Implemented only if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_cntsc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_cntsc">FEAT_CNTSC</a> is implemented.

</div>

</div>

<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_babbbejj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_babbbejj">Table I2-2</a> shows the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_babbbejj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_babbbejj">CNTReadBase</a> control registers, in order of their offsets from the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_babbbejj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-3-Counter-module-control-and-status-register-summary?lang=en#tbl_babbbejj">CNTReadBase</a> base address. <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions?lang=en#ext_generic_timer_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions?lang=en#ext_generic_timer_registers">Generic Timer memory-mapped register descriptions</a> describes each of these registers.

<div>

| Offset          | Name                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | Type                            | Description                  |
|-----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------|------------------------------|
| `0x000`         | <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-3-CNTCV--Counter-Count-Value-register?lang=en#reg_ext_cntcv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-3-CNTCV--Counter-Count-Value-register?lang=en#reg_ext_cntcv">CNTCV</a>\[31:0\]                                        | RO                              | Counter Count Value register |
| `0x004`         | <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-3-CNTCV--Counter-Count-Value-register?lang=en#reg_ext_cntcv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-3-CNTCV--Counter-Count-Value-register?lang=en#reg_ext_cntcv">CNTCV</a>\[63:32\]                                       | RO                              |                              |
| `0x008`-`0xFCC` | \-                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | <span class="small">RES0</span> | Reserved                     |
| `0xFD0`-`0xFFC` | <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-23-CounterID-n---Counter-ID-registers--n---0---11?lang=en#reg_ext_counteridn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-23-CounterID-n---Counter-ID-registers--n---0---11?lang=en#reg_ext_counteridn">CounterID&lt;n&gt;</a> | RO                              | Counter ID registers 0-11    |

Table I2-2 CNTReadBase memory map

</div>
