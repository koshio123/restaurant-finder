# This script generates Pydantic models from JSON schema files located in the shared/schemas directory.
# It uses the datamodel-codegen tool to create the models and save them in the models directory.

datamodel-codegen --input ../../shared/schemas/ --input-file-type jsonschema --output models/