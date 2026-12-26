##### ​J1.4.177 IPAValid

##### J1.4.177 IPAValid

<div>

    // IPAValid()
    // ==========
    // Return TRUE if the IPA is reported for the abort
    readonly func IPAValid(fault : FaultRecord) => boolean
    begin
        assert fault.statuscode != Fault_None;
        if fault.gpcf.gpf != GPCF_None then
            return fault.secondstage;
        elsif fault.s2fs1walk then
            return fault.statuscode IN {
                Fault_AccessFlag,
                Fault_Permission,
                Fault_Translation,
                Fault_AddressSize
            };
        elsif fault.secondstage then
            return fault.statuscode IN {
                Fault_AccessFlag,
                Fault_Translation,
                Fault_AddressSize
            } || (IsFeatureImplemented(FEAT_EAESR) && fault.statuscode == Fault_Permission);
        else
            return FALSE;
        end;
    end;

</div>
