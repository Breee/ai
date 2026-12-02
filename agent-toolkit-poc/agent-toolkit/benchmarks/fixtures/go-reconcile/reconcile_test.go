package reconcile
import "testing"
func TestConvergence(t *testing.T) {
 for _, c := range [][2]int{{0,3},{3,3},{5,2},{3,0}} {
  got:=Desired(c[0],c[1]); if got!=c[1] || Desired(got,c[1])!=got { t.Fatalf("current=%d target=%d got=%d",c[0],c[1],got) }
 }
}
