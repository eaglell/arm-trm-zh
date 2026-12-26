##### ​J1.4.258 IsSErrorEdgeTriggered

##### J1.4.258 IsSErrorEdgeTriggered

<div>

    // IsSErrorEdgeTriggered()
    // =======================
    // Returns TRUE if the physical SError exception is edge-triggered
    // and FALSE otherwise.
    func IsSErrorEdgeTriggered() => boolean
    begin
        if IsFeatureImplemented(FEAT_DoubleFault) then
            return TRUE;
        else
            return ImpDefBool(“Edge-triggered SError”);
        end;
    end;

</div>
