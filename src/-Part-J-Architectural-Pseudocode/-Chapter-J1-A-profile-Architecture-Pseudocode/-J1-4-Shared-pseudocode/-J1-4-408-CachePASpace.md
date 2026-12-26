##### ​J1.4.408 CachePASpace

##### J1.4.408 CachePASpace

<div>

    // CachePASpace
    // ============
    type CachePASpace of enumeration {
        CPAS_NonSecure,
        CPAS_Any,                   // Applicable only for DC *SW / IC IALLU* in Root state:
                                    // match entries from any PA Space
        CPAS_RealmNonSecure,        // Applicable only for DC *SW / IC IALLU* in Realm state:
                                    // match entries from Realm or Non-Secure PAS
        CPAS_Realm,
        CPAS_Root,
        CPAS_SystemAgent,           // Applicable only for DC by PA:
                                    // match entries from the System Agent PAS
        CPAS_NonSecureProtected,    // Applicable only for DC by PA:
                                    // match entries from the Non-Secure Protected PAS
        CPAS_NA6,                   // Reserved
        CPAS_NA7,                   // Reserved
        CPAS_SecureNonSecure,       // Applicable only for DC *SW / IC IALLU* in Secure state:
                                    // match entries from Secure or Non-Secure PAS
        CPAS_Secure
    };

</div>
