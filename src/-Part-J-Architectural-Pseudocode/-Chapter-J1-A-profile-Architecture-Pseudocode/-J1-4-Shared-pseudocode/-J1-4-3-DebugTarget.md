##### ​J1.4.3 DebugTarget

##### J1.4.3 DebugTarget

<div>

    // DebugTarget()
    // =============
    // Returns the debug exception target Exception level
    func DebugTarget() => bits(2)
    begin
        let ss : SecurityState = CurrentSecurityState();
        return DebugTargetFrom(ss);
    end;

</div>
