##### ​J1.4.44 IsPASValid

##### J1.4.44 IsPASValid

<div>

    // IsPASValid()
    // ============
    // Returns TRUE if the given value of ‘pas’ is not reserved, and FALSE otherwise.
    func IsPASValid(pas : bits(2)) => boolean
    begin
        case pas of
            when ‘00’ => return IsFeatureImplemented(FEAT_Secure);
            when ‘01’ => return TRUE;
            when ‘10’ => return IsFeatureImplemented(FEAT_RME);
            when ‘11’ => return IsFeatureImplemented(FEAT_RME);
        end;
    end;

</div>
