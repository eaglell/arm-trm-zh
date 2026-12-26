##### ​H9.2.27
EDECCR, External Debug Exception Catch Control Register

##### H9.2.27 EDECCR, External Debug Exception Catch Control Register

The EDECCR characteristics are:

Purpose  
Controls Exception Catch debug events. For more information, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-4-Exception-Catch-debug-event?lang=en#exception_catch_debug_event" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-4-Exception-Catch-debug-event?lang=en#exception_catch_debug_event">‘Exception Catch debug event’</a>.

<!-- -->

Configuration  
External register EDECCR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-26-OSECCR-EL1--OS-Lock-Exception-Catch-Control-Register?lang=en#reg_aarch64_oseccr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-26-OSECCR-EL1--OS-Lock-Exception-Catch-Control-Register?lang=en#reg_aarch64_oseccr_el1">OSECCR_EL1[31:0]</a>.

External register EDECCR bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-21-DBGOSECCR--Debug-OS-Lock-Exception-Catch-Control-Register?lang=en#reg_aarch32_dbgoseccr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-21-DBGOSECCR--Debug-OS-Lock-Exception-Catch-Control-Register?lang=en#reg_aarch32_dbgoseccr">DBGOSECCR[31:0]</a>.

EDECCR is in the Core power domain.

<!-- -->

Attributes  
EDECCR is a 32-bit register.

###### Field descriptions

<div id="ext_edeccr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4db?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4db" />

</div>

<span id="field_ext_edeccr_fieldset_0_reserved">Bits \[31:23\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edeccr_fieldset_0_rlr2">RLR2, bit \[22\]</span>  
<span id="field_ext_edeccr_fieldset_0_rlr2_rlr2">When FEAT_RME is implemented:</span>  
Controls exception catch on exception return to Realm EL2 in conjunction with EDECCR.RLE2.

<table>
<thead>
<tr class="header">
<th><strong>RLR2</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If EDECCR.RLE2 is 0, then Exception Catch debug events are disabled for Realm EL2.</p>
<p>If EDECCR.RLE2 is 1, then Exception Catch debug events are enabled for exception entry and exception return to Realm EL2.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If EDECCR.RLE2 is 0, then Exception Catch debug events are enabled for exception returns to Realm EL2.</p>
<p>If EDECCR.RLE2 is 1, then Exception Catch debug events are enabled for exception entry to Realm EL2.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edeccr_fieldset_0_rlr2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edeccr_fieldset_0_rlr1">RLR1, bit \[21\]</span>  
<span id="field_ext_edeccr_fieldset_0_rlr1_rlr1">When FEAT_RME is implemented:</span>  
Controls exception catch on exception return to Realm EL1 in conjunction with EDECCR.RLE1.

<table>
<thead>
<tr class="header">
<th><strong>RLR1</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If EDECCR.RLE1 is 0, then Exception Catch debug events are disabled for Realm EL1.</p>
<p>If EDECCR.RLE1 is 1, then Exception Catch debug events are enabled for exception entry and exception return to Realm EL1.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If EDECCR.RLE1 is 0, then Exception Catch debug events are enabled for exception returns to Realm EL1.</p>
<p>If EDECCR.RLE1 is 1, then Exception Catch debug events are enabled for exception entry to Realm EL1.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edeccr_fieldset_0_rlr1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edeccr_fieldset_0_rlr0">RLR0, bit \[20\]</span>  
<span id="field_ext_edeccr_fieldset_0_rlr0_rlr0">When FEAT_RME is implemented:</span>  
Controls exception catch on exception return to Realm EL0.

| **RLR0** | **Meaning**                                                                  |
|----------|------------------------------------------------------------------------------|
| `'0'`    | Exception Catch debug events are disabled for Realm EL0.                     |
| `'1'`    | Exception Catch debug events are enabled for exception returns to Realm EL0. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edeccr_fieldset_0_rlr0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_EDECCR_fieldset_0_Reserved">Bit \[19\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edeccr_fieldset_0_rle2">RLE2, bit \[18\]</span>  
<span id="field_ext_edeccr_fieldset_0_rle2_rle2">When FEAT_RME is implemented:</span>  
Controls exception catch on exception entry to Realm EL2. Also controls exception catch on exception return to Realm EL2 in conjunction with EDECCR.RLR2.

<table>
<thead>
<tr class="header">
<th><strong>RLE2</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If EDECCR.RLR2 is 0, then Exception Catch debug events are disabled for Realm EL2.</p>
<p>If EDECCR.RLR2 is 1, then Exception Catch debug events are enabled for exception returns to Realm EL2.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If EDECCR.RLR2 is 0, then Exception Catch debug events are enabled for exception entry and exception return to Realm EL2.</p>
<p>If EDECCR.RLR2 is 1, then Exception Catch debug events are enabled for exception entry to Realm EL2.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edeccr_fieldset_0_rle2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edeccr_fieldset_0_rle1">RLE1, bit \[17\]</span>  
<span id="field_ext_edeccr_fieldset_0_rle1_rle1">When FEAT_RME is implemented:</span>  
Controls exception catch on exception entry to Realm EL1. Also controls exception catch on exception return to Realm EL1 in conjunction with EDECCR.RLR1.

<table>
<thead>
<tr class="header">
<th><strong>RLE1</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If EDECCR.RLR1 is 0, then Exception Catch debug events are disabled for Realm EL1.</p>
<p>If EDECCR.RLR1 is 1, then Exception Catch debug events are enabled for exception returns to Realm EL1.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If EDECCR.RLR1 is 0, then Exception Catch debug events are enabled for exception entry and exception return to Realm EL1.</p>
<p>If EDECCR.RLR1 is 1, then Exception Catch debug events are enabled for exception entry to Realm EL1.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edeccr_fieldset_0_rle1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_edeccr_fieldset_0_rle0">RLE0, bit \[16\]</span>  
Access to this field is <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_edeccr_fieldset_0_nsr3">NSR3, bit \[15\]</span>  
Access to this field is <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edeccr_fieldset_0_nsr2">NSR2, bit \[14\]</span>  
<span id="field_ext_edeccr_fieldset_0_nsr2_nsr2">When FEAT_Debugv8p2 is implemented and Non-secure EL2 is implemented:</span>  
Controls exception catch on exception return to Non-secure EL2 in conjunction with EDECCR.NSE2.

<table>
<thead>
<tr class="header">
<th><strong>NSR2</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If EDECCR.NSE2 is 0, then Exception Catch debug events are disabled for Non-secure EL2.</p>
<p>If EDECCR.NSE2 is 1, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to Non-secure EL2.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If EDECCR.NSE2 is 0, then Exception Catch debug events are enabled for exception returns to Non-secure EL2.</p>
<p>If EDECCR.NSE2 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to Non-secure EL2.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edeccr_fieldset_0_nsr2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edeccr_fieldset_0_nsr1">NSR1, bit \[13\]</span>  
<span id="field_ext_edeccr_fieldset_0_nsr1_nsr1">When FEAT_Debugv8p2 is implemented and Non-secure EL1 is implemented:</span>  
Controls exception catch on exception return to Non-secure EL1 in conjunction with EDECCR.NSE1.

<table>
<thead>
<tr class="header">
<th><strong>NSR1</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If EDECCR.NSE1 is 0, then Exception Catch debug events are disabled for Non-secure EL1.</p>
<p>If EDECCR.NSE1 is 1, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to Non-secure EL1.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If EDECCR.NSE1 is 0, then Exception Catch debug events are enabled for exception returns to Non-secure EL1.</p>
<p>If EDECCR.NSE1 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to Non-secure EL1.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edeccr_fieldset_0_nsr1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edeccr_fieldset_0_nsr0">NSR0, bit \[12\]</span>  
<span id="field_ext_edeccr_fieldset_0_nsr0_nsr0">When FEAT_Debugv8p2 is implemented and Non-secure EL0 is implemented:</span>  
Controls exception catch on exception return to Non-secure EL0.

| **NSR0** | **Meaning**                                                                       |
|----------|-----------------------------------------------------------------------------------|
| `'0'`    | Exception Catch debug events are disabled for Non-secure EL0.                     |
| `'1'`    | Exception Catch debug events are enabled for exception returns to Non-secure EL0. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edeccr_fieldset_0_nsr0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edeccr_fieldset_0_sr3">SR3, bit \[11\]</span>  
<span id="field_ext_edeccr_fieldset_0_sr3_sr3">When FEAT_Debugv8p2 is implemented and EL3 is implemented:</span>  
Controls exception catch on exception return to EL3 in conjunction with EDECCR.SE3.

<table>
<thead>
<tr class="header">
<th><strong>SR3</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If EDECCR.SE3 is 0, then Exception Catch debug events are disabled for EL3.</p>
<p>If EDECCR.SE3 is 1, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to EL3.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If EDECCR.SE3 is 0, then Exception Catch debug events are enabled for exception returns to EL3.</p>
<p>If EDECCR.SE3 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to EL3.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edeccr_fieldset_0_sr3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edeccr_fieldset_0_sr2">SR2, bit \[10\]</span>  
<span id="field_ext_edeccr_fieldset_0_sr2_sr2">When FEAT_Debugv8p2 is implemented and FEAT_SEL2 is implemented:</span>  
Controls exception catch on exception return to Secure EL2 in conjunction with EDECCR.SE2.

<table>
<thead>
<tr class="header">
<th><strong>SR2</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If EDECCR.SE2 is 0, then Exception Catch debug events are disabled for Secure EL2.</p>
<p>If EDECCR.SE2 is 1, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to Secure EL2.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If EDECCR.SE2 is 0, then Exception Catch debug events are enabled for exception returns to Secure EL2.</p>
<p>If EDECCR.SE2 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to Secure EL2.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edeccr_fieldset_0_sr2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edeccr_fieldset_0_sr1">SR1, bit \[9\]</span>  
<span id="field_ext_edeccr_fieldset_0_sr1_sr1">When FEAT_Debugv8p2 is implemented and Secure EL1 is implemented:</span>  
Controls exception catch on exception return to Secure EL1 in conjunction with EDECCR.SE1.

<table>
<thead>
<tr class="header">
<th><strong>SR1</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If EDECCR.SE1 is 0, then Exception Catch debug events are disabled for Secure EL1.</p>
<p>If EDECCR.SE1 is 1, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to Secure EL1.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If EDECCR.SE1 is 0, then Exception Catch debug events are enabled for exception returns to Secure EL1.</p>
<p>If EDECCR.SE1 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to Secure EL1.</p></td>
</tr>
</tbody>
</table>

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edeccr_fieldset_0_sr1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edeccr_fieldset_0_sr0">SR0, bit \[8\]</span>  
<span id="field_ext_edeccr_fieldset_0_sr0_sr0">When FEAT_Debugv8p2 is implemented and Secure EL0 is implemented:</span>  
Controls exception catch on exception return to Secure EL0.

| **SR0** | **Meaning**                                                                   |
|---------|-------------------------------------------------------------------------------|
| `'0'`   | Exception Catch debug events are disabled for Secure EL0.                     |
| `'1'`   | Exception Catch debug events are enabled for exception returns to Secure EL0. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edeccr_fieldset_0_sr0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_edeccr_fieldset_0_nse3">NSE3, bit \[7\]</span>  
Access to this field is <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edeccr_fieldset_0_nse2">NSE2, bit \[6\]</span>  
<span id="field_ext_edeccr_fieldset_0_nse2_nse2">When FEAT_Debugv8p2 is implemented and Non-secure EL2 is implemented:</span>  
Controls exception catch on exception entry to Non-secure EL2. Also controls exception catch on exception return to Non-secure EL2 in conjunction with EDECCR.NSR2.

<table>
<thead>
<tr class="header">
<th><strong>NSE2</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If EDECCR.NSR2 is 0, then Exception Catch debug events are disabled for Non-secure EL2.</p>
<p>If EDECCR.NSR2 is 1, then Exception Catch debug events are enabled for exception returns to Non-secure EL2.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If EDECCR.NSR2 is 0, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to Non-secure EL2.</p>
<p>If EDECCR.NSR2 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to Non-secure EL2.</p></td>
</tr>
</tbody>
</table>

> #### Note
>
> It is <span class="small">IMPLEMENTATION DEFINED</span> whether a reset entry to an Exception level will generate an Exception Catch debug event.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_EDECCR_fieldset_0_NSE2_NSE2">When Non-secure EL2 is implemented:</span>  
Coarse-grained exception catch for Non-secure EL2. Controls Exception Catch debug events for Non-secure EL2.

| **NSE2** | **Meaning**                                                   |
|----------|---------------------------------------------------------------|
| `'0'`    | Exception Catch debug events are disabled for Non-secure EL2. |
| `'1'`    | Exception Catch debug events are enabled for Non-secure EL2.  |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edeccr_fieldset_0_nse2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edeccr_fieldset_0_nse1">NSE1, bit \[5\]</span>  
<span id="field_ext_edeccr_fieldset_0_nse1_nse1">When FEAT_Debugv8p2 is implemented and Non-secure EL1 is implemented:</span>  
Controls exception catch on exception entry to Non-secure EL1. Also controls exception catch on exception return to Non-secure EL1 in conjunction with EDECCR.NSR1.

<table>
<thead>
<tr class="header">
<th><strong>NSE1</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If EDECCR.NSR1 is 0, then Exception Catch debug events are disabled for Non-secure EL1.</p>
<p>If EDECCR.NSR1 is 1, then Exception Catch debug events are enabled for exception returns to Non-secure EL1.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If EDECCR.NSR1 is 0, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to Non-secure EL1.</p>
<p>If EDECCR.NSR1 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to Non-secure EL1.</p></td>
</tr>
</tbody>
</table>

> #### Note
>
> It is <span class="small">IMPLEMENTATION DEFINED</span> whether a reset entry to an Exception level will generate an Exception Catch debug event.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_EDECCR_fieldset_0_NSE1_NSE1">When Non-secure EL1 is implemented:</span>  
Coarse-grained exception catch for Non-secure EL1. Controls Exception Catch debug events for Non-secure EL1.

| **NSE1** | **Meaning**                                                   |
|----------|---------------------------------------------------------------|
| `'0'`    | Exception Catch debug events are disabled for Non-secure EL1. |
| `'1'`    | Exception Catch debug events are enabled for Non-secure EL1.  |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edeccr_fieldset_0_nse1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_edeccr_fieldset_0_nse0">NSE0, bit \[4\]</span>  
Access to this field is <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edeccr_fieldset_0_se3">SE3, bit \[3\]</span>  
<span id="field_ext_edeccr_fieldset_0_se3_se3">When FEAT_Debugv8p2 is implemented and EL3 is implemented:</span>  
Controls exception catch on exception entry to EL3. Also controls exception catch on exception return to EL3 in conjunction with EDECCR.SR3.

<table>
<thead>
<tr class="header">
<th><strong>SE3</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If EDECCR.SR3 is 0, then Exception Catch debug events are disabled for EL3.</p>
<p>If EDECCR.SR3 is 1, then Exception Catch debug events are enabled for exception returns to EL3.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If EDECCR.SR3 is 0, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to EL3.</p>
<p>If EDECCR.SR3 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to EL3.</p></td>
</tr>
</tbody>
</table>

> #### Note
>
> It is <span class="small">IMPLEMENTATION DEFINED</span> whether a reset entry to an Exception level will generate an Exception Catch debug event.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_EDECCR_fieldset_0_SE3_SE3">When FEAT_Debugv8p2 is not implemented and EL3 is implemented:</span>  
Coarse-grained exception catch for EL3. Controls Exception Catch debug events for EL3.

| **SE3** | **Meaning**                                        |
|---------|----------------------------------------------------|
| `'0'`   | Exception Catch debug events are disabled for EL3. |
| `'1'`   | Exception Catch debug events are enabled for EL3.  |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edeccr_fieldset_0_se3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edeccr_fieldset_0_se2">SE2, bit \[2\]</span>  
<span id="field_ext_edeccr_fieldset_0_se2_se2">When FEAT_Debugv8p2 is implemented and FEAT_SEL2 is implemented:</span>  
Controls exception catch on exception entry to Secure EL2. Also controls exception catch on exception return to Secure EL2 in conjunction with EDECCR.SR2.

<table>
<thead>
<tr class="header">
<th><strong>SE2</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If EDECCR.SR2 is 0, then Exception Catch debug events are disabled for Secure EL2.</p>
<p>If EDECCR.SR2 is 1, then Exception Catch debug events are enabled for exception returns to Secure EL2.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If EDECCR.SR2 is 0, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to Secure EL2.</p>
<p>If EDECCR.SR2 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to Secure EL2.</p></td>
</tr>
</tbody>
</table>

> #### Note
>
> It is <span class="small">IMPLEMENTATION DEFINED</span> whether a reset entry to an Exception level will generate an Exception Catch debug event.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edeccr_fieldset_0_se2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edeccr_fieldset_0_se1">SE1, bit \[1\]</span>  
<span id="field_ext_edeccr_fieldset_0_se1_se1">When FEAT_Debugv8p2 is implemented and Secure EL1 is implemented:</span>  
Controls exception catch on exception entry to Secure EL1. Also controls exception catch on exception return to Secure EL1 in conjunction with EDECCR.SR1.

<table>
<thead>
<tr class="header">
<th><strong>SE1</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0'</code></p></td>
<td><p>If EDECCR.SR1 is 0, then Exception Catch debug events are disabled for Secure EL1.</p>
<p>If EDECCR.SR1 is 1, then Exception Catch debug events are enabled for exception returns to Secure EL1.</p></td>
</tr>
<tr class="even">
<td><p><code>'1'</code></p></td>
<td><p>If EDECCR.SR1 is 0, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to Secure EL1.</p>
<p>If EDECCR.SR1 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to Secure EL1.</p></td>
</tr>
</tbody>
</table>

> #### Note
>
> It is <span class="small">IMPLEMENTATION DEFINED</span> whether a reset entry to an Exception level will generate an Exception Catch debug event.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_EDECCR_fieldset_0_SE1_SE1">When Secure EL1 is implemented:</span>  
Coarse-grained exception catch for Secure EL1. Controls Exception Catch debug events for Secure EL1.

| **SE1** | **Meaning**                                               |
|---------|-----------------------------------------------------------|
| `'0'`   | Exception Catch debug events are disabled for Secure EL1. |
| `'1'`   | Exception Catch debug events are enabled for Secure EL1.  |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_edeccr_fieldset_0_se1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_edeccr_fieldset_0_se0">SE0, bit \[0\]</span>  
Access to this field is <span class="small">RES0</span>.

###### Accessing EDECCR

EDECCR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0x098`    | EDECCR       |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
