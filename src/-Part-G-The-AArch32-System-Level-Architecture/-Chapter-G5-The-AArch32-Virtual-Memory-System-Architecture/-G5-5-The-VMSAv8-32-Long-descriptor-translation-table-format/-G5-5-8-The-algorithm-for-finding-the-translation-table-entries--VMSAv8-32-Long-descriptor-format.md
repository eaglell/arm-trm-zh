##### ​G5.5.8 The algorithm for finding the
translation table entries, VMSAv8-32 Long-descriptor format

##### G5.5.8 The algorithm for finding the translation table entries, VMSAv8-32 Long-descriptor format

This section gives the algorithm for finding the translation table entry that corresponds to a given IA, for each required level of lookup. The algorithm encodes the descriptions of address translation given earlier in this section. The VMSAv8-32 Long-descriptor format uses a 4KB translation granule.

The description uses the following terms:

BaseAddr  
The base address for the level of lookup, as defined by:

- For the initial lookup level, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#cegcjgag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#cegcjgag">TTBR</a>.BADDR base address field in the appropriate <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#cegcjgag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#cegcjgag">TTBR</a>, see the description of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#chdiijii" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#chdiijii">T<em>n</em>SZ</a>.

- Otherwise, the translation table address returned by the previous level of lookup.

IA  
The supplied IA for this stage of translation.

<span id="chdiijii">T*n*SZ</span>  
The translation table size for this stage of translation:

For PL1&0 stage 1  
Either:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr">TTBCR</a>.T0SZ if the translation is using <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-167-TTBR0--Translation-Table-Base-Register-0?lang=en#reg_aarch32_ttbr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-167-TTBR0--Translation-Table-Base-Register-0?lang=en#reg_aarch32_ttbr0">TTBR0</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-165-TTBCR--Translation-Table-Base-Control-Register?lang=en#reg_aarch32_ttbcr">TTBCR</a>.T1SZ if the translation is using <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-168-TTBR1--Translation-Table-Base-Register-1?lang=en#reg_aarch32_ttbr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-168-TTBR1--Translation-Table-Base-Register-1?lang=en#reg_aarch32_ttbr1">TTBR1</a>.

For PL1&0 stage 2  
<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-172-VTCR--Virtualization-Translation-Control-Register?lang=en#reg_aarch32_vtcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-172-VTCR--Virtualization-Translation-Control-Register?lang=en#reg_aarch32_vtcr">VTCR</a>.T0SZ. The translation uses <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-173-VTTBR--Virtualization-Translation-Table-Base-Register?lang=en#reg_aarch32_vttbr">VTTBR</a>.

For EL2 stage 1  
<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-76-HTCR--Hyp-Translation-Control-Register?lang=en#reg_aarch32_htcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-76-HTCR--Hyp-Translation-Control-Register?lang=en#reg_aarch32_htcr">HTCR</a>.T0SZ. The translation uses <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-78-HTTBR--Hyp-Translation-Table-Base-Register?lang=en#reg_aarch32_httbr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-78-HTTBR--Hyp-Translation-Table-Base-Register?lang=en#reg_aarch32_httbr">HTTBR</a>.

SL0  
<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-172-VTCR--Virtualization-Translation-Control-Register?lang=en#reg_aarch32_vtcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-172-VTCR--Virtualization-Translation-Control-Register?lang=en#reg_aarch32_vtcr">VTCR</a>.SL0. Applies to the Non-secure PL1&0 stage 2 translation only.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#tbl_chdchcai" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#tbl_chdchcai">Table G5-6</a> shows the Translation Table descriptor address, for each level of lookup. The table shows only architecturally-valid programming of the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#cegejbje" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#cegejbje">TCR</a>. See also <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-5-Selecting-between-TTBR0-and-TTBR1--VMSAv8-32-Long-descriptor-translation-table-format?lang=en#chdeciag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-5-Selecting-between-TTBR0-and-TTBR1--VMSAv8-32-Long-descriptor-translation-table-format?lang=en#chdeciag">Possible errors in programming the translation table registers</a>.

<div>

<table id="tbl_chdchcai">
<caption>Table G5-6 Translation table entry addresses, VMSAv8-32 using Long-descriptor format</caption>
<thead>
<tr class="header">
<th> </th>
<th colspan="2">Entry address and conditions</th>
<th> </th>
</tr>
<tr class="odd">
<th>Lookup level</th>
<th>Stage 1 translation</th>
<th>Stage 2 translation</th>
<th>General conditions</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>One</td>
<td><p>BaseAddr[39:<em>x</em>]:IA[<em>y</em>:30]:<code>0b000</code></p>
<p>if<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#fn_tbl_chdchcai_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#fn_tbl_chdchcai_a"><sup>a</sup></a> 0 ≤ T<em>n</em>SZ ≤ 1 then <em>x</em> = (5 - T<em>n</em>SZ)</p></td>
<td><p>BaseAddr[39:<em>x</em>]:IA[<em>y</em>:30]:<code>0b000</code></p>
<p>if SL0<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#fn_tbl_chdchcai_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#fn_tbl_chdchcai_b"><sup>b</sup></a> == 1 then</p>
<p>    if<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#fn_tbl_chdchcai_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#fn_tbl_chdchcai_a"><sup>a</sup></a> -8 ≤ T0SZ ≤ 1 then <em>x</em> = (5 - T0SZ)</p></td>
<td><em>y</em> = (<em>x</em> + 26)</td>
</tr>
<tr class="even">
<td>Two</td>
<td>BaseAddr[39:<em>x</em>]:IA[<em>y</em>:21]:<code>0b000</code> if<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#fn_tbl_chdchcai_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#fn_tbl_chdchcai_a"><sup>a</sup></a> 2 ≤ T<em>n</em>SZ ≤ 7 then <em>x</em> = (14 - T<em>n</em>SZ) else<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#fn_tbl_chdchcai_c" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#fn_tbl_chdchcai_c"><sup>c</sup></a> <em>x</em> =12</td>
<td><p>BaseAddr[39:<em>x</em>]:IA[<em>y</em>:21]:<code>0b000</code></p>
<p>if SL0 == 0 then</p>
<p>    if<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#fn_tbl_chdchcai_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#fn_tbl_chdchcai_a"><sup>a</sup></a> -2 ≤ T0SZ ≤ 7 then <em>x</em> = (14 - T0SZ)</p>
<p>elsif<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#fn_tbl_chdchcai_c" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#fn_tbl_chdchcai_c"><sup>c</sup></a> SL0<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#fn_tbl_chdchcai_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-8-The-algorithm-for-finding-the-translation-table-entries--VMSAv8-32-Long-descriptor-format?lang=en#fn_tbl_chdchcai_b"><sup>b</sup></a> == 1 then <em>x</em> = 12</p></td>
<td><em>y</em> = (<em>x</em> + 17)</td>
</tr>
<tr class="odd">
<td>Three</td>
<td>BaseAddr[39:12]:IA[20:12]:<code>0b000</code></td>
<td>BaseAddr[39:12]:IA[20:12]:<code>0b000</code></td>
<td>-</td>
</tr>
</tbody>
</table>

Table G5-6 Translation table entry addresses, VMSAv8-32 using Long-descriptor format

<div>

<span id="fn_tbl_chdchcai_a">a.</span> This line indicates the range of permitted values for T*n*SZ, for a lookup that starts at this level, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-6-VMSAv8-32-Long-descriptor-translation-table-format-address-lookup-levels?lang=en#chddjecj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-5-The-VMSAv8-32-Long-descriptor-translation-table-format/-G5-5-6-VMSAv8-32-Long-descriptor-translation-table-format-address-lookup-levels?lang=en#chddjecj">Use of concatenated translation tables for the initial stage 2 lookup</a>.

<span id="fn_tbl_chdchcai_b">b.</span> SL0 == 0 if the initial lookup is level 2, SL0 == 1 if the initial lookup is level 1.

<span id="fn_tbl_chdchcai_c">c.</span> This is the case where this level of lookup is not the initial level of lookup.

</div>

</div>
