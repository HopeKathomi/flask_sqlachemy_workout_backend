from marshmallow import Schema, fields, validate

class WorkoutSchema(Schema):
    id = fields.Integer(dump_only=True)
    workout_id =fields.Integer(dump_only=True)
    exercise_id =fields.Integer(dump_only=True)
    reps = fields.Integer(validate=validate.length(min=0))


workout_schema = WorkoutSchema()
data = workout_schema.load({
    "reps" : -1
})

print(data)
