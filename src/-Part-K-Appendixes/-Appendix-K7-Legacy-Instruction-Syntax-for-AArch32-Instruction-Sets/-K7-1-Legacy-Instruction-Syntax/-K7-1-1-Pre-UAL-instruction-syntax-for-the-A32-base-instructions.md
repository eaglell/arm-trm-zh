##### ​K7.1.1 Pre-UAL instruction syntax for the
A32 base instructions

##### K7.1.1 Pre-UAL instruction syntax for the A32 base instructions

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K7-Legacy-Instruction-Syntax-for-AArch32-Instruction-Sets/-K7-1-Legacy-Instruction-Syntax/-K7-1-1-Pre-UAL-instruction-syntax-for-the-A32-base-instructions?lang=en#tbl_babcegfh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K7-Legacy-Instruction-Syntax-for-AArch32-Instruction-Sets/-K7-1-Legacy-Instruction-Syntax/-K7-1-1-Pre-UAL-instruction-syntax-for-the-A32-base-instructions?lang=en#tbl_babcegfh">Table K7-1</a> lists the syntax for the A32 base instructions that have changed after UAL was introduced.

<div>

<table id="tbl_babcegfh">
<caption>Table K7-1 Pre-UAL instruction syntax for the A32 base instructions</caption>
<thead>
<tr class="header">
<th>Pre-UAL syntax</th>
<th>UAL equivalent</th>
<th>See</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><code>ADC&lt;c&gt;S</code></td>
<td><code>ADCS&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-1-ADC--ADCS--immediate-?lang=en#isa_adc_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-1-ADC--ADCS--immediate-?lang=en#isa_adc_i">ADC, ADCS (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-2-ADC--ADCS--register-?lang=en#isa_adc_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-2-ADC--ADCS--register-?lang=en#isa_adc_r">ADC, ADCS (register)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-3-ADC--ADCS--register-shifted-register-?lang=en#isa_adc_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-3-ADC--ADCS--register-shifted-register-?lang=en#isa_adc_rr">ADC, ADCS (register-shifted register)</a></p></td>
</tr>
<tr class="even">
<td><code>ADD&lt;c&gt;S</code></td>
<td><code>ADDS&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-5-ADD--ADDS--immediate-?lang=en#isa_add_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-5-ADD--ADDS--immediate-?lang=en#isa_add_i">ADD, ADDS (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-6-ADD--ADDS--register-?lang=en#isa_add_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-6-ADD--ADDS--register-?lang=en#isa_add_r">ADD, ADDS (register)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-7-ADD--ADDS--register-shifted-register-?lang=en#isa_add_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-7-ADD--ADDS--register-shifted-register-?lang=en#isa_add_rr">ADD, ADDS (register-shifted register)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-8-ADD--ADDS--SP-plus-immediate-?lang=en#isa_add_sp_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-8-ADD--ADDS--SP-plus-immediate-?lang=en#isa_add_sp_i">ADD, ADDS (SP plus immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-9-ADD--ADDS--SP-plus-register-?lang=en#isa_add_sp_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-9-ADD--ADDS--SP-plus-register-?lang=en#isa_add_sp_r">ADD, ADDS (SP plus register)</a></p></td>
</tr>
<tr class="odd">
<td><code>AND&lt;c&gt;S</code></td>
<td><code>ANDS&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-11-AND--ANDS--immediate-?lang=en#isa_and_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-11-AND--ANDS--immediate-?lang=en#isa_and_i">AND, ANDS (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-12-AND--ANDS--register-?lang=en#isa_and_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-12-AND--ANDS--register-?lang=en#isa_and_r">AND, ANDS (register)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-13-AND--ANDS--register-shifted-register-?lang=en#isa_and_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-13-AND--ANDS--register-shifted-register-?lang=en#isa_and_rr">AND, ANDS (register-shifted register)</a></p></td>
</tr>
<tr class="even">
<td><code>BIC&lt;c&gt;S</code></td>
<td><code>BICS&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-21-BIC--BICS--immediate-?lang=en#isa_bic_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-21-BIC--BICS--immediate-?lang=en#isa_bic_i">BIC, BICS (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-22-BIC--BICS--register-?lang=en#isa_bic_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-22-BIC--BICS--register-?lang=en#isa_bic_r">BIC, BICS (register)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-23-BIC--BICS--register-shifted-register-?lang=en#isa_bic_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-23-BIC--BICS--register-shifted-register-?lang=en#isa_bic_rr">BIC, BICS (register-shifted register)</a></p></td>
</tr>
<tr class="odd">
<td><code>EOR&lt;c&gt;S</code></td>
<td><code>EORS&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-49-EOR--EORS--immediate-?lang=en#isa_eor_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-49-EOR--EORS--immediate-?lang=en#isa_eor_i">EOR, EORS (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-50-EOR--EORS--register-?lang=en#isa_eor_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-50-EOR--EORS--register-?lang=en#isa_eor_r">EOR, EORS (register)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-51-EOR--EORS--register-shifted-register-?lang=en#isa_eor_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-51-EOR--EORS--register-shifted-register-?lang=en#isa_eor_rr">EOR, EORS (register-shifted register)</a></p></td>
</tr>
<tr class="even">
<td><code>LDC&lt;c&gt;L</code></td>
<td><code>LDCL&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-65-LDC--immediate-?lang=en#isa_ldc_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-65-LDC--immediate-?lang=en#isa_ldc_i">LDC (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-66-LDC--literal-?lang=en#isa_ldc_l" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-66-LDC--literal-?lang=en#isa_ldc_l">LDC (literal)</a></p></td>
</tr>
<tr class="odd">
<td><code>LDM&lt;c&gt;IA</code>, <code>LDM&lt;c&gt;FD</code></td>
<td><code>LDM&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-67-LDM--LDMIA--LDMFD?lang=en#isa_ldm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-67-LDM--LDMIA--LDMFD?lang=en#isa_ldm">LDM, LDMIA, LDMFD</a></td>
</tr>
<tr class="even">
<td><code>LDM&lt;c&gt;DA</code>, <code>LDM&lt;c&gt;FA</code></td>
<td><code>LDMDA&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-70-LDMDA--LDMFA?lang=en#isa_ldmda" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-70-LDMDA--LDMFA?lang=en#isa_ldmda">LDMDA, LDMFA</a></td>
</tr>
<tr class="odd">
<td><code>LDM&lt;c&gt;DB</code>, <code>LDM&lt;c&gt;EA</code></td>
<td><code>LDMDB&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-71-LDMDB--LDMEA?lang=en#isa_ldmdb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-71-LDMDB--LDMEA?lang=en#isa_ldmdb">LDMDB, LDMEA</a></td>
</tr>
<tr class="even">
<td><code>LDM&lt;c&gt;IB</code>, <code>LDM&lt;c&gt;ED</code></td>
<td><code>LDMIB&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-72-LDMIB--LDMED?lang=en#isa_ldmib" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-72-LDMIB--LDMED?lang=en#isa_ldmib">LDMIB, LDMED</a></td>
</tr>
<tr class="odd">
<td><code>LDR&lt;c&gt;B</code></td>
<td><code>LDRB&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-76-LDRB--immediate-?lang=en#isa_ldrb_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-76-LDRB--immediate-?lang=en#isa_ldrb_i">LDRB (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-77-LDRB--literal-?lang=en#isa_ldrb_l" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-77-LDRB--literal-?lang=en#isa_ldrb_l">LDRB (literal)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-78-LDRB--register-?lang=en#isa_ldrb_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-78-LDRB--register-?lang=en#isa_ldrb_r">LDRB (register)</a></p></td>
</tr>
<tr class="even">
<td><code>LDR&lt;c&gt;BT</code></td>
<td><code>LDRBT&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-79-LDRBT?lang=en#isa_ldrbt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-79-LDRBT?lang=en#isa_ldrbt">LDRBT</a></td>
</tr>
<tr class="odd">
<td><code>LDR&lt;c&gt;D</code></td>
<td><code>LDRD&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-80-LDRD--immediate-?lang=en#isa_ldrd_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-80-LDRD--immediate-?lang=en#isa_ldrd_i">LDRD (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-81-LDRD--literal-?lang=en#isa_ldrd_l" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-81-LDRD--literal-?lang=en#isa_ldrd_l">LDRD (literal)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-82-LDRD--register-?lang=en#isa_ldrd_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-82-LDRD--register-?lang=en#isa_ldrd_r">LDRD (register)</a></p></td>
</tr>
<tr class="even">
<td><code>LDR&lt;c&gt;H</code></td>
<td><code>LDRH&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-87-LDRH--immediate-?lang=en#isa_ldrh_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-87-LDRH--immediate-?lang=en#isa_ldrh_i">LDRH (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-88-LDRH--literal-?lang=en#isa_ldrh_l" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-88-LDRH--literal-?lang=en#isa_ldrh_l">LDRH (literal)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-89-LDRH--register-?lang=en#isa_ldrh_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-89-LDRH--register-?lang=en#isa_ldrh_r">LDRH (register)</a></p></td>
</tr>
<tr class="odd">
<td><code>LDR&lt;c&gt;SB</code></td>
<td><code>LDRSB&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-91-LDRSB--immediate-?lang=en#isa_ldrsb_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-91-LDRSB--immediate-?lang=en#isa_ldrsb_i">LDRSB (immediate)</a>.</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-92-LDRSB--literal-?lang=en#isa_ldrsb_l" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-92-LDRSB--literal-?lang=en#isa_ldrsb_l">LDRSB (literal)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-93-LDRSB--register-?lang=en#isa_ldrsb_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-93-LDRSB--register-?lang=en#isa_ldrsb_r">LDRSB (register)</a></p></td>
</tr>
<tr class="even">
<td><code>LDR&lt;c&gt;SH</code></td>
<td><code>LDRSH&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-95-LDRSH--immediate-?lang=en#isa_ldrsh_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-95-LDRSH--immediate-?lang=en#isa_ldrsh_i">LDRSH (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-96-LDRSH--literal-?lang=en#isa_ldrsh_l" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-96-LDRSH--literal-?lang=en#isa_ldrsh_l">LDRSH (literal)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-97-LDRSH--register-?lang=en#isa_ldrsh_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-97-LDRSH--register-?lang=en#isa_ldrsh_r">LDRSH (register)</a></p></td>
</tr>
<tr class="odd">
<td><code>LDR&lt;c&gt;T</code></td>
<td><code>LDRT&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-99-LDRT?lang=en#isa_ldrt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-99-LDRT?lang=en#isa_ldrt">LDRT</a></td>
</tr>
<tr class="even">
<td><code>MLA&lt;c&gt;S</code></td>
<td><code>MLAS&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-110-MLA--MLAS?lang=en#isa_mla" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-110-MLA--MLAS?lang=en#isa_mla">MLA, MLAS</a></td>
</tr>
<tr class="odd">
<td><code>LSLS</code> <code>&lt;Rd&gt;</code>, <code>&lt;Rn&gt;</code>, <code>#0</code></td>
<td><code>MOVS</code> <code>&lt;Rd&gt;</code>, <code>&lt;Rm&gt;</code></td>
<td rowspan="2"><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-112-MOV--MOVS--immediate-?lang=en#isa_mov_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-112-MOV--MOVS--immediate-?lang=en#isa_mov_i">MOV, MOVS (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-113-MOV--MOVS--register-?lang=en#isa_mov_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-113-MOV--MOVS--register-?lang=en#isa_mov_r">MOV, MOVS (register)</a></p></td>
</tr>
<tr class="even">
<td><code>MOV&lt;c&gt;S</code></td>
<td><code>MOVS&lt;c&gt;</code></td>
</tr>
<tr class="odd">
<td><code>MUL&lt;c&gt;S</code></td>
<td><code>MULS&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-123-MUL--MULS?lang=en#isa_mul" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-123-MUL--MULS?lang=en#isa_mul">MUL, MULS</a></td>
</tr>
<tr class="even">
<td><code>MVN&lt;c&gt;S</code></td>
<td><code>MVNS&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-124-MVN--MVNS--immediate-?lang=en#isa_mvn_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-124-MVN--MVNS--immediate-?lang=en#isa_mvn_i">MVN, MVNS (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-125-MVN--MVNS--register-?lang=en#isa_mvn_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-125-MVN--MVNS--register-?lang=en#isa_mvn_r">MVN, MVNS (register)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-126-MVN--MVNS--register-shifted-register-?lang=en#isa_mvn_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-126-MVN--MVNS--register-shifted-register-?lang=en#isa_mvn_rr">MVN, MVNS (register-shifted register)</a></p></td>
</tr>
<tr class="odd">
<td><code>ORR&lt;c&gt;S</code></td>
<td><code>ORRS&lt;C&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-130-ORR--ORRS--immediate-?lang=en#isa_orr_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-130-ORR--ORRS--immediate-?lang=en#isa_orr_i">ORR, ORRS (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-131-ORR--ORRS--register-?lang=en#isa_orr_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-131-ORR--ORRS--register-?lang=en#isa_orr_r">ORR, ORRS (register)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-132-ORR--ORRS--register-shifted-register-?lang=en#isa_orr_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-132-ORR--ORRS--register-shifted-register-?lang=en#isa_orr_rr">ORR, ORRS (register-shifted register)</a></p></td>
</tr>
<tr class="even">
<td><code>QADDSUBX</code></td>
<td><code>QASX</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-149-QASX?lang=en#isa_qasx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-149-QASX?lang=en#isa_qasx">QASX</a></td>
</tr>
<tr class="odd">
<td><code>QSUBADDX</code></td>
<td><code>QSAX</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-152-QSAX?lang=en#isa_qsax" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-152-QSAX?lang=en#isa_qsax">QSAX</a></td>
</tr>
<tr class="even">
<td><code>RSB&lt;c&gt;S</code></td>
<td><code>RSBS&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-167-RSB--RSBS--immediate-?lang=en#isa_rsb_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-167-RSB--RSBS--immediate-?lang=en#isa_rsb_i">RSB, RSBS (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-168-RSB--RSBS--register-?lang=en#isa_rsb_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-168-RSB--RSBS--register-?lang=en#isa_rsb_r">RSB, RSBS (register)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-169-RSB--RSBS--register-shifted-register-?lang=en#isa_rsb_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-169-RSB--RSBS--register-shifted-register-?lang=en#isa_rsb_rr">RSB, RSBS (register-shifted register)</a></p></td>
</tr>
<tr class="odd">
<td><code>RSC&lt;c&gt;S</code></td>
<td><code>RSCS&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-170-RSC--RSCS--immediate-?lang=en#isa_rsc_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-170-RSC--RSCS--immediate-?lang=en#isa_rsc_i">RSC, RSCS (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-171-RSC--RSCS--register-?lang=en#isa_rsc_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-171-RSC--RSCS--register-?lang=en#isa_rsc_r">RSC, RSCS (register)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-172-RSC--RSCS--register-shifted-register-?lang=en#isa_rsc_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-172-RSC--RSCS--register-shifted-register-?lang=en#isa_rsc_rr">RSC, RSCS (register-shifted register)</a></p></td>
</tr>
<tr class="even">
<td><code>SADDSUBX</code></td>
<td><code>SASX</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-175-SASX?lang=en#isa_sasx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-175-SASX?lang=en#isa_sasx">SASX</a></td>
</tr>
<tr class="odd">
<td><code>SBC&lt;c&gt;S</code></td>
<td><code>SBCS&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-177-SBC--SBCS--immediate-?lang=en#isa_sbc_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-177-SBC--SBCS--immediate-?lang=en#isa_sbc_i">SBC, SBCS (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-178-SBC--SBCS--register-?lang=en#isa_sbc_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-178-SBC--SBCS--register-?lang=en#isa_sbc_r">SBC, SBCS (register)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-179-SBC--SBCS--register-shifted-register-?lang=en#isa_sbc_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-179-SBC--SBCS--register-shifted-register-?lang=en#isa_sbc_rr">SBC, SBCS (register-shifted register)</a></p></td>
</tr>
<tr class="even">
<td><code>SHADDSUBX</code></td>
<td><code>SHASX</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-189-SHASX?lang=en#isa_shasx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-189-SHASX?lang=en#isa_shasx">SHASX</a></td>
</tr>
<tr class="odd">
<td><code>SHSUBADDX</code></td>
<td><code>SHSAX</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-190-SHSAX?lang=en#isa_shsax" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-190-SHSAX?lang=en#isa_shsax">SHSAX</a></td>
</tr>
<tr class="even">
<td><code>SMI&lt;c&gt;</code></td>
<td><code>SMC&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-375-SMC?lang=en#isa_smc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-375-SMC?lang=en#isa_smc">SMC</a></td>
</tr>
<tr class="odd">
<td><code>SMLAL&lt;c&gt;S</code></td>
<td><code>SMLALS&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-196-SMLAL--SMLALS?lang=en#isa_smlal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-196-SMLAL--SMLALS?lang=en#isa_smlal">SMLAL, SMLALS</a></td>
</tr>
<tr class="even">
<td><code>SMULL&lt;c&gt;S</code></td>
<td><code>SMULLS&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-207-SMULL--SMULLS?lang=en#isa_smull" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-207-SMULL--SMULLS?lang=en#isa_smull">SMULL, SMULLS</a></td>
</tr>
<tr class="odd">
<td><code>SSUBADDX&lt;c&gt;</code></td>
<td><code>SSAX&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-213-SSAX?lang=en#isa_ssax" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-213-SSAX?lang=en#isa_ssax">SSAX</a></td>
</tr>
<tr class="even">
<td><code>STC&lt;c&gt;L</code></td>
<td><code>STCL&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-217-STC?lang=en#isa_stc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-217-STC?lang=en#isa_stc">STC</a></td>
</tr>
<tr class="odd">
<td><code>STM&lt;c&gt;EA</code>, <code>STM&lt;c&gt;IA</code></td>
<td><code>STM&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-225-STM--STMIA--STMEA?lang=en#isa_stm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-225-STM--STMIA--STMEA?lang=en#isa_stm">STM, STMIA, STMEA</a></td>
</tr>
<tr class="even">
<td><code>STM&lt;c&gt;DA</code>, <code>STM&lt;c&gt;ED</code></td>
<td><code>STMDA&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-227-STMDA--STMED?lang=en#isa_stmda" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-227-STMDA--STMED?lang=en#isa_stmda">STMDA, STMED</a></td>
</tr>
<tr class="odd">
<td><code>STM&lt;c&gt;DB</code>, <code>STM&lt;c&gt;FD</code></td>
<td><code>STMDB&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-228-STMDB--STMFD?lang=en#isa_stmdb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-228-STMDB--STMFD?lang=en#isa_stmdb">STMDB, STMFD</a></td>
</tr>
<tr class="even">
<td><code>STM&lt;c&gt;IB</code>, <code>STM&lt;c&gt;FA</code></td>
<td><code>STMIB&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-229-STMIB--STMFA?lang=en#isa_stmib" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-229-STMIB--STMFA?lang=en#isa_stmib">STMIB, STMFA</a></td>
</tr>
<tr class="odd">
<td><code>STR&lt;c&gt;B</code></td>
<td><code>STRB&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-232-STRB--immediate-?lang=en#isa_strb_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-232-STRB--immediate-?lang=en#isa_strb_i">STRB (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-233-STRB--register-?lang=en#isa_strb_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-233-STRB--register-?lang=en#isa_strb_r">STRB (register)</a></p></td>
</tr>
<tr class="even">
<td><code>STR&lt;c&gt;BT</code></td>
<td><code>STRBT&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-234-STRBT?lang=en#isa_strbt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-234-STRBT?lang=en#isa_strbt">STRBT</a></td>
</tr>
<tr class="odd">
<td><code>STR&lt;c&gt;D</code></td>
<td><code>STRD&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-235-STRD--immediate-?lang=en#isa_strd_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-235-STRD--immediate-?lang=en#isa_strd_i">STRD (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-236-STRD--register-?lang=en#isa_strd_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-236-STRD--register-?lang=en#isa_strd_r">STRD (register)</a></p></td>
</tr>
<tr class="even">
<td><code>STR&lt;c&gt;H</code></td>
<td><code>STRH&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-241-STRH--immediate-?lang=en#isa_strh_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-241-STRH--immediate-?lang=en#isa_strh_i">STRH (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-242-STRH--register-?lang=en#isa_strh_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-242-STRH--register-?lang=en#isa_strh_r">STRH (register)</a></p></td>
</tr>
<tr class="odd">
<td><code>STR&lt;c&gt;T</code></td>
<td><code>STRT&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-244-STRT?lang=en#isa_strt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-244-STRT?lang=en#isa_strt">STRT</a></td>
</tr>
<tr class="even">
<td><code>SUB&lt;c&gt;S</code></td>
<td><code>SUBS&lt;c&gt;</code></td>
<td><p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i">SUB, SUBS (immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-247-SUB--SUBS--register-?lang=en#isa_sub_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-247-SUB--SUBS--register-?lang=en#isa_sub_r">SUB, SUBS (register)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-248-SUB--SUBS--register-shifted-register-?lang=en#isa_sub_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-248-SUB--SUBS--register-shifted-register-?lang=en#isa_sub_rr">SUB, SUBS (register-shifted register)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-249-SUB--SUBS--SP-minus-immediate-?lang=en#isa_sub_sp_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-249-SUB--SUBS--SP-minus-immediate-?lang=en#isa_sub_sp_i">SUB, SUBS (SP minus immediate)</a>,</p>
<p><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-250-SUB--SUBS--SP-minus-register-?lang=en#isa_sub_sp_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-250-SUB--SUBS--SP-minus-register-?lang=en#isa_sub_sp_r">SUB, SUBS (SP minus register)</a></p></td>
</tr>
<tr class="odd">
<td><code>SWI</code></td>
<td><code>SVC</code></td>
<td><a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-471-SVC?lang=en#isa_svc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-471-SVC?lang=en#isa_svc">SVC</a></td>
</tr>
<tr class="even">
<td><code>UADDSUBX</code></td>
<td><code>UASX</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-268-UASX?lang=en#isa_uasx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-268-UASX?lang=en#isa_uasx">UASX</a></td>
</tr>
<tr class="odd">
<td><code>UHADDSUBX</code></td>
<td><code>UHASX</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-274-UHASX?lang=en#isa_uhasx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-274-UHASX?lang=en#isa_uhasx">UHASX</a></td>
</tr>
<tr class="even">
<td><code>UHSUBADDX</code></td>
<td><code>UHSAX</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-275-UHSAX?lang=en#isa_uhsax" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-275-UHSAX?lang=en#isa_uhsax">UHSAX</a></td>
</tr>
<tr class="odd">
<td><code>UMLAL&lt;c&gt;S</code></td>
<td><code>UMLALS&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-279-UMLAL--UMLALS?lang=en#isa_umlal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-279-UMLAL--UMLALS?lang=en#isa_umlal">UMLAL, UMLALS</a></td>
</tr>
<tr class="even">
<td><code>UMULL&lt;c&gt;S</code></td>
<td><code>UMULLS&lt;c&gt;</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-280-UMULL--UMULLS?lang=en#isa_umull" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-280-UMULL--UMULLS?lang=en#isa_umull">UMULL, UMULLS</a></td>
</tr>
<tr class="odd">
<td><code>UQADDSUBX</code></td>
<td><code>UQASX</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-283-UQASX?lang=en#isa_uqasx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-283-UQASX?lang=en#isa_uqasx">UQASX</a></td>
</tr>
<tr class="even">
<td><code>UQSUBADDX</code></td>
<td><code>UQSAX</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-284-UQSAX?lang=en#isa_uqsax" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-284-UQSAX?lang=en#isa_uqsax">UQSAX</a></td>
</tr>
<tr class="odd">
<td><code>USUBADDX</code></td>
<td><code>USAX</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-291-USAX?lang=en#isa_usax" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-291-USAX?lang=en#isa_usax">USAX</a></td>
</tr>
<tr class="even">
<td><code>UEXT8</code></td>
<td><code>UXTB</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-297-UXTB?lang=en#isa_uxtb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-297-UXTB?lang=en#isa_uxtb">UXTB</a></td>
</tr>
<tr class="odd">
<td><code>UEXT16</code></td>
<td><code>UXTH</code></td>
<td><a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-299-UXTH?lang=en#isa_uxth" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-299-UXTH?lang=en#isa_uxth">UXTH</a></td>
</tr>
</tbody>
</table>

Table K7-1 Pre-UAL instruction syntax for the A32 base instructions

</div>
