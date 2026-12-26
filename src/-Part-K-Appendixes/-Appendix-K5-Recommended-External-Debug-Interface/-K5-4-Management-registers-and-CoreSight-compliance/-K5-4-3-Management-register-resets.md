##### ​K5.4.3 Management register resets

##### K5.4.3 Management register resets

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-3-Management-register-resets?lang=en#tbl_cihjejgb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-3-Management-register-resets?lang=en#tbl_cihjejgb">Table K5-10</a> shows the management register resets. This table does not include:

- Read-only identification registers that have a fixed value from reset. These registers include those with the DEVAFFn, DEVARCH, DEVID{n}, DEVTYPE, PIDRn, and CIDRn mnemonics.

- Registers that have the AUTHSTATUS mnemonic. This is a read-only status register that reflects the status outside of the reset domain of the register.

- Registers that have the LAR mnemonic. These are write-only registers that only have an effect on writes.

All other fields in the management registers are reset to an <span class="small">IMPLEMENTATION DEFINED</span> value which can be <span class="small">UNKNOWN</span>. The registers are in the reset domain specified in the table.

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-3-Management-register-resets?lang=en#tbl_cihjejgb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-3-Management-register-resets?lang=en#tbl_cihjejgb">Table K5-10</a> shows a summary of the management register resets.

<div>

<table id="tbl_cihjejgb">
<caption>Table K5-10 Management register resets</caption>
<thead>
<tr class="header">
<th>Register</th>
<th>Reset domain</th>
<th>Field</th>
<th>Value</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-26-CTIITCTRL--CTI-Integration-mode-Control-register?lang=en#reg_ext_ctiitctrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-26-CTIITCTRL--CTI-Integration-mode-Control-register?lang=en#reg_ext_ctiitctrl">CTIITCTRL</a></p>
<p><a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-31-EDITCTRL--External-Debug-Integration-mode-Control-register?lang=en#reg_ext_editctrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-31-EDITCTRL--External-Debug-Integration-mode-Control-register?lang=en#reg_ext_editctrl">EDITCTRL</a></p>
<p><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-40-PMITCTRL--Performance-Monitors-Integration-mode-Control-register?lang=en#reg_pmu_pmitctrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-40-PMITCTRL--Performance-Monitors-Integration-mode-Control-register?lang=en#reg_pmu_pmitctrl">PMITCTRL</a></p></td>
<td><span class="small">IMPLEMENTATION DEFINED</span></td>
<td>IME</td>
<td>0</td>
<td>Integration mode enable</td>
</tr>
<tr class="even">
<td><a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-4-DBGCLAIMCLR-EL1--Debug-CLAIM-Tag-Clear-Register?lang=en#reg_ext_dbgclaimclr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-4-DBGCLAIMCLR-EL1--Debug-CLAIM-Tag-Clear-Register?lang=en#reg_ext_dbgclaimclr_el1">DBGCLAIMCLR_EL1</a></td>
<td>Cold reset</td>
<td>CLAIM</td>
<td><code>0x00</code></td>
<td rowspan="2">CLAIM tags</td>
</tr>
<tr class="odd">
<td><a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-12-CTICLAIMCLR--CTI-CLAIM-Tag-Clear-register?lang=en#reg_ext_cticlaimclr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-12-CTICLAIMCLR--CTI-CLAIM-Tag-Clear-register?lang=en#reg_ext_cticlaimclr">CTICLAIMCLR</a></td>
<td>External debug</td>
<td>CLAIM</td>
<td><code>0x0000_0000</code></td>
</tr>
<tr class="even">
<td><p><a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-28-CTILSR--CTI-Lock-Status-Register?lang=en#reg_ext_ctilsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-28-CTILSR--CTI-Lock-Status-Register?lang=en#reg_ext_ctilsr">CTILSR</a><a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-3-Management-register-resets?lang=en#fn_tbl_cihjejgb_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-3-Management-register-resets?lang=en#fn_tbl_cihjejgb_a"><sup>a</sup></a></p>
<p><a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-34-EDLSR--External-Debug-Lock-Status-Register?lang=en#reg_ext_edlsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-34-EDLSR--External-Debug-Lock-Status-Register?lang=en#reg_ext_edlsr">EDLSR</a><a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-3-Management-register-resets?lang=en#fn_tbl_cihjejgb_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-3-Management-register-resets?lang=en#fn_tbl_cihjejgb_a"><sup>a</sup></a></p>
<p><a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-42-PMLSR--Performance-Monitors-Lock-Status-Register?lang=en#reg_pmu_pmlsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-42-PMLSR--Performance-Monitors-Lock-Status-Register?lang=en#reg_pmu_pmlsr">PMLSR</a><a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-3-Management-register-resets?lang=en#fn_tbl_cihjejgb_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-3-Management-register-resets?lang=en#fn_tbl_cihjejgb_a"><sup>a</sup></a></p></td>
<td>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is implemented, reset by Cold reset, otherwise External debug.</td>
<td>SLK</td>
<td>1</td>
<td>Software Lock</td>
</tr>
</tbody>
</table>

Table K5-10 Management register resets

<div>

<span id="fn_tbl_cihjejgb_a">a.</span> Only if the <span class="small">OPTIONAL</span> Software Lock is implemented

</div>

</div>
