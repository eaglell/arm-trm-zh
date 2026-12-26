##### ​J1.4.189 CPASAtPAS

##### J1.4.189 CPASAtPAS

<div>

    // CPASAtPAS()
    // ===========
    // Get cache PA space for given PA space.
    readonly func CPASAtPAS(pas : PASpace) => CachePASpace
    begin
        case pas of
            when PAS_NonSecure =>
                return CPAS_NonSecure;
            when PAS_Secure =>
                return CPAS_Secure;
            when PAS_Root =>
                return CPAS_Root;
            when PAS_Realm =>
                return CPAS_Realm;
            when PAS_SystemAgent =>
                return CPAS_SystemAgent;
            when PAS_NonSecureProtected =>
                return CPAS_NonSecureProtected;
            when PAS_NA6 =>
                return CPAS_NA6;
            when PAS_NA7 =>
                return CPAS_NA7;
            otherwise =>
                unreachable;
        end;
    end;

</div>
