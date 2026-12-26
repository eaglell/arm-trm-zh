##### ​D21.9.3 Behavior when a PMG is
out-of-range

##### D21.9.3 Behavior when a PMG is out-of-range

<div class="documents-inline-definition-list">

R <sub>VPZPD</sub>  
<div id="vpzpd">

In MPAMv1:

When a PMG from an <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx">MPAMn_ELx</a>.PMG_D or <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx">MPAMn_ELx</a>.PMG_I field is *out-of-range*, the behavior is a <span class="small">CONSTRAINED UNPREDICTABLE</span> choice of:

- The out-of-range PMG is replaced by any in-range PMG.

- The out-of-range PMG is replaced by the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-2-The-Default-PMG?lang=en#mpam_default_pmg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-2-The-Default-PMG?lang=en#mpam_default_pmg">Default PMG</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QGHNW</sub>  
<div id="qghnw">

In MPAMv2:

When a PMG from an <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx">MPAMn_ELx</a>.PMG or <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#mpamn_elx">MPAMn_ELx</a>.altPMG field is out-of-range, the behavior is a <span class="small">CONSTRAINED UNPREDICTABLE</span> choice of:

- The out-of-range PMG is replaced by any in-range PMG.

- The out-of-range PMG is replaced by the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-2-The-Default-PMG?lang=en#mpam_default_pmg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-4-Performance-Monitoring-Groups--PMGs-/-D21-4-2-The-Default-PMG?lang=en#mpam_default_pmg">Default PMG</a>.

</div>

</div>
