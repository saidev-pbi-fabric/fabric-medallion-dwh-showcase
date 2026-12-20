// Seed model rows for each test file. Requires the fixture; npm test checks aggregate behavior.
import fixture from './model-rows.fixture.json'
import { setSnapshot } from '../explorer/data'

setSnapshot(fixture)
