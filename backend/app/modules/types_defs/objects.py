from ..db.models import Faculty
from ...api.schemas.faculties import FacultyPut, FacultyPatch
from ...api.schemas.groups import GroupPut, GroupPatch
from ...api.schemas.subjects import SubjectPatch, SubjectPut
from ...api.schemas.grades import GradePatch, GradePut

type FacultyReturn = Faculty | None
type FacultyTypeUpdate = FacultyPut | FacultyPatch

type GroupTypeUpdate = GroupPut | GroupPatch

type SubjectTypeUpdate = SubjectPut | SubjectPatch

type GradeTypeUpdate = GradePut | GradePatch
