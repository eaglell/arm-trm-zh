##### ​J1.4.9 HaveSoftwareLock

##### J1.4.9 HaveSoftwareLock

<div>

    // HaveSoftwareLock()
    // ==================
    // Returns TRUE if Software Lock is implemented.
    func HaveSoftwareLock(component : Component) => boolean
    begin
        if IsFeatureImplemented(FEAT_Debugv8p4) then
            return FALSE;
        end;
        if IsFeatureImplemented(FEAT_DoPD) && component != Component_CTI then
            return FALSE;
        end;
        case component of
            when Component_ETE =>
                return ImpDefBool(“ETE has Software Lock”);
            when Component_Debug =>
                return ImpDefBool(“Debug has Software Lock”);
            when Component_PMU =>
                return ImpDefBool(“PMU has Software Lock”);
            when Component_CTI =>
                return ImpDefBool(“CTI has Software Lock”);
            otherwise =>
                unreachable;
        end;
    end;

</div>
