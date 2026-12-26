##### ​J1.2.508 CurrentVL

##### J1.2.508 CurrentVL

<div>

    // CurrentVL
    // =========
    readonly func CurrentVL() => VecLen
    begin
        return (if IsFeatureImplemented(FEAT_SME) && PSTATE.SM == ‘1’ then CurrentSVL()
                                                                      else CurrentNSVL());
    end;

</div>
