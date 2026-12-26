##### ​J1.2.284 EIESB

##### J1.2.284 EIESB

<div>

    // EIESB
    // =====
    // Implementation options for the ID_AA64MMFR4_EL1.EIESB exception-entry behavior.
    type EIESB of enumeration {
         EIESB_None,                         // 0b0000
         EIESB_Before_EL3_Conditional,       // 0b0001
         EIESB_Before_All_Conditional,       // 0b0010
         EIESB_Before_All_NonSError,         // 0b0011
         EIESB_After_EL3_Conditional         // 0b1111
     };

</div>
