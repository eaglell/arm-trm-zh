##### ​J1.4.844 DecodePASpace

##### J1.4.844 DecodePASpace

<div>

    // DecodePASpace()
    // ===============
    // Decode the target PA Space
    pure func DecodePASpace(nse2 : bit, nse : bit, ns : bit) => PASpace
    begin
        case nse2::nse::ns of
            when ‘000’ => return PAS_Secure;
            when ‘001’ => return PAS_NonSecure;
            when ‘010’ => return PAS_Root;
            when ‘011’ => return PAS_Realm;
            when ‘100’ => return PAS_SystemAgent;
            when ‘101’ => return PAS_NonSecureProtected;
            when ‘110’ => return PAS_NA6;
            when ‘111’ => return PAS_NA7;
            otherwise  => unreachable;
        end;
    end;

</div>
